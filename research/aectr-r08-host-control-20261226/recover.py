"""Finite two-job host recovery probe, not an automated general shell interface."""
import json,pathlib,hashlib,sqlite3,sys,subprocess,datetime
P=pathlib.Path(__file__).parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
id=sys.argv[1];assert id in ('A','B')
handoff_sha=sys.argv[2];assert sha(P/'handoff.json')==handoff_sha
f=json.loads((P/'handoff.json').read_bytes());j=f['jobs'][id];root=P.parent/j['root']
with sqlite3.connect(P/'queue.db',timeout=10) as db:
 db.execute('BEGIN IMMEDIATE');row=db.execute('SELECT state,receipt FROM jobs WHERE id=?',(id,)).fetchone()
 if row[0]=='COMPLETE':
  print(json.dumps({'status':'ALREADY_COMPLETE_NO_REEXECUTION','receipt':json.loads(row[1])},sort_keys=True));sys.exit(0)
 assert row[0]=='PENDING'
 assert sha(root/j['script'])==j['script_sha256'] and sha(root/j['expected'])==j['expected_sha256']
 for n,h in j['pins'].items():assert sha(root/n)==h
 t=datetime.datetime.now(datetime.timezone.utc).isoformat()
 # Only exact pinned local read-only verifiers. Running inside transaction, no external side effects.
 r=subprocess.run([sys.executable,str(root/j['script'])],cwd=root,capture_output=True,timeout=45)
 output_sha=hashlib.sha256(r.stdout).hexdigest()
 result={'status':'PASS_SCOPED_HOST_RECOVERY_WORK' if r.returncode==0 and output_sha==j['expected_sha256'] else 'HOLD','task':id,'actual_start_utc':t,'finish_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_pin_count':len(j['pins']),'exit':r.returncode,'actual_output_sha256':output_sha,'expected_output_sha256':j['expected_sha256'],'recovery_source_commit':j['fixed_commit'],'native_event_wake':'NOT_PROVEN','handoff_sha256':handoff_sha}
 if result['status']=='PASS_SCOPED_HOST_RECOVERY_WORK':
  db.execute("UPDATE jobs SET state='COMPLETE',receipt=? WHERE id=?",(json.dumps(result,sort_keys=True),id))
 else:
  db.execute("UPDATE jobs SET state='HOLD',receipt=? WHERE id=?",(json.dumps(result,sort_keys=True),id))
 print(json.dumps(result,sort_keys=True))
