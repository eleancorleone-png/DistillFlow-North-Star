"""Synthetic-only, local receipt recovery diagnostic. No order path."""
import base64, gzip, hashlib, json, os, sqlite3, sys
from pathlib import Path
from decimal import Decimal
from fractions import Fraction
ROOT=Path(__file__).resolve().parent
def enc(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(x): return hashlib.sha256(x).hexdigest()
def require(b,why):
    if not b: raise ValueError(why)
def fixed():
    metric=gzip.decompress(base64.b64decode(json.loads((ROOT/'metrics.json').read_bytes())['derived']['base64'],validate=True))
    funding=(ROOT/'funding.jsonl').read_bytes()
    require(sha(metric)=='348068b33e70fff83dc31330c0a9f386502722dda57769043324f1a29f622984','METRICS_PIN')
    require(sha(funding)=='85e78cc4f5c81107a730c28a91e75a1348b0ab4a61b363f2c5a89de0a71aeef5','FUNDING_PIN')
    m=json.loads(metric)
    rows=[]
    require(len(m['cases'])==156 and len({c['case_id'] for c in m['cases']})==156,'COUNT')
    for c in m['cases']:
        rows.append(('metric:'+c['case_id'],sha(enc(c)),None,'OBSERVED'))
    for i,c in enumerate(map(json.loads,funding.splitlines()[:-1])):
        a=c['actual']; f=a['funding_events']
        require(len(f)==(0 if a['hold'] else 1),'FUNDING_SHAPE')
        n=None if a['hold'] else int(Decimal(f[0]['value'])*1000000)
        rows.append((f'funding:{i}',sha(enc(c)),n,'REFUSED' if a['hold'] else 'POSTED'))
    require(len(rows)==167,'COUNT')
    return rows
ROWS=fixed()
TASK=sha(enc(ROWS))
def connect(path):
    db=sqlite3.connect(path,timeout=10,isolation_level=None)
    db.execute('pragma journal_mode=DELETE')
    db.execute('pragma synchronous=FULL')
    return db
def init(path):
    require(not Path(path).exists(),'EXISTS')
    d=connect(path)
    d.executescript('''
    CREATE TABLE state (id INTEGER PRIMARY KEY CHECK(id=1),task TEXT NOT NULL,epoch INTEGER NOT NULL,revoked INTEGER NOT NULL,watermark INTEGER NOT NULL);
    CREATE TABLE effect (seq INTEGER PRIMARY KEY,case_id TEXT UNIQUE NOT NULL,task TEXT NOT NULL,digest TEXT NOT NULL,outcome TEXT NOT NULL);
    CREATE TABLE funding (seq INTEGER PRIMARY KEY,case_id TEXT UNIQUE NOT NULL,micros INTEGER NOT NULL);
    CREATE TABLE outbox (seq INTEGER PRIMARY KEY,case_id TEXT UNIQUE NOT NULL,digest TEXT NOT NULL);
    ''')
    d.execute('insert into state values(1,?,1,0,0)',(TASK,))
    d.close()
def audit(d):
    require(d.execute('pragma quick_check').fetchall()==[('ok',)],'INTEGRITY')
    state=d.execute('select * from state').fetchall()
    require(len(state)==1 and state[0][:2]==(1,TASK),'TASK')
    _,_,epoch,revoked,w=state[0]
    require(type(w) is int and 0<=w<=len(ROWS),'WATERMARK')
    exp=ROWS[:w]
    require(d.execute('select * from effect order by seq').fetchall()==[(i,c,TASK,h,o) for i,(c,h,n,o) in enumerate(exp,1)],'EFFECT_BIND')
    require(d.execute('select * from funding order by seq').fetchall()==[(i,c,n) for i,(c,h,n,o) in enumerate(exp,1) if n is not None],'FUNDING_BIND')
    require(d.execute('select * from outbox order by seq').fetchall()==[(i,c,h) for i,(c,h,n,o) in enumerate(exp,1)],'OUTBOX_BIND')
    return epoch,revoked,w
def apply(path,seq,row,epoch=1,task=TASK,crash=''):
    require(type(seq) is int and 1<=seq<=len(ROWS),'SEQUENCE')
    require(type(epoch) is int and epoch>0,'EPOCH')
    require(task==TASK,'TASK')
    require(enc(row)==enc(ROWS[seq-1]),'SOURCE_BIND')
    d=connect(path)
    try:
        d.execute('begin immediate')
        e,r,w=audit(d)
        require(epoch==e,'STALE')
        require(not r,'REVOKED')
        if seq<=w:
            d.execute('commit')
            return 'REPLAY'
        require(seq==w+1,'SEQUENCE')
        c,h,n,o=row
        d.execute('insert into effect values(?,?,?,?,?)',(seq,c,task,h,o))
        if n is not None: d.execute('insert into funding values(?,?,?)',(seq,c,n))
        d.execute('insert into outbox values(?,?,?)',(seq,c,h))
        d.execute('update state set watermark=? where id=1',(seq,))
        if crash=='before': os._exit(76)
        d.execute('commit')
        if crash=='after': os._exit(77)
        return 'APPLIED'
    finally: d.close()
def revoke(path):
    d=connect(path);d.execute('begin immediate');audit(d)
    d.execute('update state set epoch=epoch+1,revoked=1 where id=1');d.commit();d.close()
def inspect(path):
    d=connect(path);e,r,w=audit(d)
    res={'epoch':e,'revoked':r,'watermark':w,'effects':d.execute('select * from effect order by seq').fetchall(),'funding':d.execute('select * from funding order by seq').fetchall(),'outbox':d.execute('select * from outbox order by seq').fetchall()}
    d.close();return res
if __name__=='__main__':
    p,seq,crash=sys.argv[1:]; print(apply(p,int(seq),ROWS[int(seq)-1],crash=crash),flush=True)
