import p1a as p
import shutil, tempfile, subprocess, sys, json, sqlite3, gzip, base64, hashlib
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(tempfile.mkdtemp(prefix='p1a-'))
checks={}
def equal(name,a,b):
    checks[name]=a==b
    if a!=b: raise AssertionError((name,a,b))
def reject(name,fn,reason):
    try:fn()
    except ValueError as e:equal(name,str(e),reason)
    else:raise AssertionError((name,'accepted'))
def make(n): x=R/(n+'.db');p.init(x);return x
def apply(x,i,**kw):return p.apply(x,i,p.ROWS[i-1],**kw)
def fill(x,s=1,e=168):
    for i in range(s,e):equal('post_'+str(i),apply(x,i),'APPLIED')
def proc(x,i,kind): return subprocess.run([sys.executable,str(p.ROOT/'p1a.py'),str(x),str(i),kind],capture_output=True,text=True)
def change(x,sql):
    d=sqlite3.connect(x);d.execute(sql);d.commit();d.close()
# independent source accounting, no candidate logic
metric=json.loads(gzip.decompress(base64.b64decode(json.loads((p.ROOT/'metrics.json').read_bytes())['derived']['base64'])))
for c in metric['cases']:
    a=c['equity_quote8']; peak=a[0]; worst=Fraction(0)
    for v in a:
        peak=max(peak,v);worst=max(worst,Fraction(peak-v,peak))
    # archived ratios represented as rational strings/dicts; print exact schema and count independently
    assert a[0]==c['initial_equity_quote8'] and a[-1]==c['terminal_equity_quote8']
    assert len(a)==121
    def ratio(q):
        if isinstance(q,dict):return Fraction(int(q['numerator']),int(q['denominator']))
        return Fraction(q)
    assert ratio(c['net_return_exact'])==Fraction(a[-1]-a[0],a[0])
    assert ratio(c['max_drawdown_exact'])==worst
checks['independent_156_metrics']=True
b=make('base');fill(b);ref=p.inspect(b)
equal('counts',[len(ref['effects']),len(ref['funding']),len(ref['outbox']),ref['watermark']],[167,5,167,167])
fund=[]
for i,line in enumerate((p.ROOT/'funding.jsonl').read_text().splitlines()[:-1]):
    q=json.loads(line);a=q['actual']; c=q['case']; fills=a['fills']; side=Decimal(c['sign']); rate=Decimal(c['rate'])
    remaining=Decimal(fills[0]['qty'])-Decimal(fills[1]['qty'])
    if not a['hold']:
        amt=-side*remaining*Decimal(900)*rate; fund.append(int(amt*1000000))
        assert amt==Decimal(a['funding_events'][0]['value'])
    else: assert not a['funding_events']
equal('independent_funding',fund,[-54000,54000,54000,-54000,-54000])
equal('funding_rows',[r[2] for r in ref['funding']],fund)
equal('refused_zero_postings',len([r for r in ref['effects'] if r[-1]=='REFUSED']),6)
x=make('interrupted');fill(x,1,157)
equal('precommit_exit',proc(x,157,'before').returncode,76)
equal('precommit_rollback',p.inspect(x)['watermark'],156)
equal('postcommit_exit',proc(x,157,'after').returncode,77)
equal('postcommit_replay',apply(x,157),'REPLAY')
with ThreadPoolExecutor(2) as pool: outcomes=list(pool.map(lambda _:apply(x,158),range(2)))
equal('concurrent_replay',sorted(outcomes),['APPLIED','REPLAY'])
fill(x,159,168);equal('resume_exact',p.inspect(x),ref)
equal('repeat_all',len([i for i in range(1,168) if apply(x,i)=='REPLAY']),167)
equal('repeat_unchanged',p.inspect(x),ref)
reject('wrong_task',lambda:apply(x,1,task='wrong'),'TASK')
reject('swap_payload',lambda:p.apply(x,1,p.ROWS[1]),'SOURCE_BIND')
q=list(p.ROWS[0]);q[1]='wrong';reject('alter_payload',lambda:p.apply(x,1,q),'SOURCE_BIND')
y=make('gap');reject('skip_sequence',lambda:apply(y,2),'SEQUENCE')
equal('gap_unchanged',p.inspect(y)['watermark'],0)
fill(y,1,3);z=R/'snapshot.db';shutil.copyfile(y,z)
p.revoke(y);reject('stale',lambda:apply(y,3),'STALE');reject('revoked',lambda:apply(y,3,epoch=2),'REVOKED')
reject('old_snapshot_with_current_epoch',lambda:apply(z,3,epoch=2),'STALE')
equal('revoked_unchanged',p.inspect(y)['watermark'],2)
for table,col in [('effect','digest'),('outbox','digest')]:
    u=R/(table+'.db');shutil.copyfile(b,u)
    change(u,f"update {table} set {col}='mismatch' where seq=1")
    reject(table+'_corruption',lambda:p.inspect(u),table.upper()+'_BIND')
u=R/'watermark.db';shutil.copyfile(b,u);change(u,'update state set watermark=166')
reject('incorrect_watermark',lambda:p.inspect(u),'EFFECT_BIND')
u=R/'funding.db';shutil.copyfile(b,u);change(u,'update funding set micros=1 where seq=157')
reject('funding_corruption',lambda:p.inspect(u),'FUNDING_BIND')
# Count fixed whole-suite criteria separately from repeated per-item assertions.
print(json.dumps({'passed':all(checks.values()),'criteria':{k:v for k,v in checks.items() if not k.startswith('post_')},'baseline_sha256':p.sha(p.enc(ref)),'effects':len(ref['effects']),'funding_micros':fund,'funding_sum_micros':sum(fund),'outbox':len(ref['outbox']),'scope':'synthetic-only, local case result records, not reconstructed engine'},sort_keys=True))
