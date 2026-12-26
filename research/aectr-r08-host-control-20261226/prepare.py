import json,pathlib,hashlib,sqlite3
P=pathlib.Path(__file__).parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
jobs={'A':{'root':'aectr-r06','script':'audit.py','expected':'audit.json','fixed_commit':'7ac556cefe38b8a4d6ac3cd861787dde7bb9a47d'},'B':{'root':'aectr-r07','script':'verify.py','expected':'audit.json','fixed_commit':'f5af201da71d268717b827ef2cc389485cb66d5e'}}
for id,j in jobs.items():
 root=P.parent/j['root'];j['script_sha256']=sha(root/j['script']);j['expected_sha256']=sha(root/j['expected'])
 # Freeze source input and actual DB/receipt artifact bytes, not ephemeral session state.
 names=(['freeze.json','result.json','initial-result.json','i3-audit.json','i4b-audit.json','x06-audit.json','p0_helpers.py']+[x.name for x in sorted(root.glob('*.db'))]) if id=='A' else ['decisions.json','root-source.json']
 j['pins']={n:sha(root/n) for n in names}
f={'scope':'two independent one-time host recovery control jobs; exact known audit programs only, no recurring schedule, no external paid/real-data calls; NOT a generic workflow','jobs':jobs}
with (P/'handoff.json').open('x') as fobj:json.dump(f,fobj,sort_keys=True,separators=(',',':'));fobj.write('\n')
with sqlite3.connect(P/'queue.db') as db:
 db.execute('CREATE TABLE jobs(id TEXT PRIMARY KEY,state TEXT,receipt BLOB)')
 db.executemany('INSERT INTO jobs VALUES(?,\'PENDING\',NULL)',[(k,) for k in jobs])
print(json.dumps({'handoff_sha256':sha(P/'handoff.json'),'state':{'A':'PENDING','B':'PENDING'}},sort_keys=True))
