"""Finite test of an authorized local queue, not self-waking or a general executor."""
import pathlib,sys,json,sqlite3,os,subprocess,time
import p0_helpers as h
P=pathlib.Path(__file__).parent
raw=(P/'freeze.json').read_bytes();assert h.sha(raw)=='c3303e9a8dd9d9d75bf09fdd88c62d9334e6a5626e8be29746f3153c855231ef'
F=h.policy(raw)
for name,pin in F['pins'].items():assert h.sha((P/name).read_bytes())==pin
def source(n):return h.policy((P/n).read_bytes()) if n!='x06-audit.json' else json.loads((P/n).read_bytes())
def init(db,scenario):
 graph=F['scenarios'][scenario];db.executescript("CREATE TABLE meta(s TEXT,stop INTEGER); CREATE TABLE task(id TEXT PRIMARY KEY,kind TEXT,priority INTEGER,deps TEXT,gate TEXT,state TEXT,attempt INTEGER); CREATE TABLE effect(id TEXT PRIMARY KEY,result BLOB,digest TEXT); CREATE TABLE archive(id TEXT PRIMARY KEY,body BLOB,sha TEXT); CREATE TABLE gate(id TEXT PRIMARY KEY);CREATE TABLE journal(n INTEGER PRIMARY KEY,id TEXT,action TEXT,detail TEXT);")
 db.execute('INSERT INTO meta VALUES(?,0)',(scenario,))
 for t in graph:db.execute('INSERT INTO task VALUES(?,?,?,?,?,?,0)',(t['id'],t['kind'],t['priority'],json.dumps(t['deps']),t['gate'],'PENDING'))
 db.commit()
def log(db,id,action,detail=''):db.execute('INSERT INTO journal(id,action,detail) VALUES(?,?,?)',(id,action,detail))
def state(db):
 scenario,stop=db.execute('SELECT s,stop FROM meta').fetchone()
 rows=db.execute('SELECT id,kind,priority,deps,gate,state,attempt FROM task ORDER BY priority DESC,id').fetchall()
 by={r[0]:r[5] for r in rows};gates={r[0] for r in db.execute('SELECT id FROM gate')}
 eligible=[r for r in rows if r[5]=='PENDING' and all(by[d]=='VERIFIED' for d in json.loads(r[3])) and (r[4] is None or r[4] in gates)]
 if stop:decision='STOPPED'
 elif eligible:decision='NEXT_READY'
 elif all(v=='VERIFIED' for v in by.values()):decision='CLOSED'
 elif 'HOLD_UNKNOWN' in by.values():decision='HOLD_UNKNOWN'
 elif 'RUNNING' in by.values():decision='WAIT_RUNNING'
 elif any(r[5]=='PENDING' and r[4]=='approval' for r in rows):decision='BLOCKED_APPROVAL'
 elif any(r[5]=='PENDING' and r[4]=='dependency' for r in rows):decision='WAIT_ON_DEPENDENCY'
 elif any(r[5]=='FAILED' for r in rows):decision='FAILED'
 else:decision='HOLD_UNRESOLVED'
 return {'scenario':scenario,'decision':decision,'ready':[r[0] for r in eligible] if not stop else [],'tasks':by,'effects':db.execute('SELECT count(*) FROM effect').fetchone()[0]}
def claim(db):
 with db:
  db.execute('BEGIN IMMEDIATE');s=state(db)
  if s['decision']!='NEXT_READY':return None,s
  id=s['ready'][0];kind,attempt=db.execute('SELECT kind,attempt FROM task WHERE id=?',(id,)).fetchone()
  assert attempt<F['max_attempts']
  db.execute("UPDATE task SET state='RUNNING',attempt=attempt+1 WHERE id=?",(id,));log(db,id,'CLAIM',str(attempt+1))
  return (id,kind,attempt+1),None
def actual(kind,db):
 if kind=='i3':
  a=source('i3-audit.json');assert a['dbs']['crash']['effects']==0 and a['dbs']['feedback']['route']==['A','C'] and a['dbs']['no_feedback']['route']==['A','B']
  return {'verified':'I3','feedback':a['dbs']['feedback']['route'],'crash_effects':0}
 if kind=='i4b':
  a=source('i4b-audit.json');assert a['all_final_stopped'] and a['race_count']==sum(a['counts'].values())==8
  return {'verified':'I4B','races':a['race_count'],'counts':a['counts']}
 if kind=='x06':
  a=source('x06-audit.json');assert a['native_virtual_decisions']==120000 and len({x['orders'] for x in a['arms']})==1 and len({x['fills'] for x in a['arms']})==1 and a['real_orders']==0
  return {'verified':'X06','arms':[x['workers'] for x in a['arms']],'equal_orders':a['arms'][0]['orders']}
 if kind=='join':
  a=db.execute('SELECT id,digest FROM effect ORDER BY id').fetchall();assert [x[0] for x in a]==['A','B']
  return {'verified':'JOIN','inputs':a}
 if kind=='archive':
  a=db.execute("SELECT result,digest FROM effect WHERE id='A'").fetchone();assert h.sha(a[0])==a[1]
  return {'verified':'ARCHIVE','body_sha':a[1],'body':a[0].decode()}
 if kind=='verify_archive':
  a=db.execute("SELECT body,sha FROM archive WHERE id='R'").fetchone();assert a and h.sha(a[0])==a[1]
  return {'verified':'ARCHIVE_READBACK','sha':a[1]}
 raise AssertionError('NO_OTHER_TASK')
def step(db,fault=None):
 claim_result,s=claim(db)
 if not claim_result:return {'started':False,'state':s}
 id,kind,attempt=claim_result
 # These fault injection modes are permitted only in their named frozen test scenario.
 scenario=state(db)['scenario']
 if fault=='tool_fail':
  assert scenario=='tool_failure' and id=='A' and attempt==1
  r=subprocess.run([sys.executable,'-c','raise SystemExit(17)'],capture_output=True)
  assert r.returncode==17
  with db:
   db.execute('BEGIN IMMEDIATE');assert not db.execute('SELECT 1 FROM effect WHERE id=?',(id,)).fetchone()
   db.execute("UPDATE task SET state='PENDING' WHERE id=?",(id,));log(db,id,'ACTUAL_TOOL_EXIT','17; known no business effect')
  return {'started':True,'id':id,'outcome':'KNOWN_FAILURE_RETRY_READY','state':state(db)}
 if fault=='crash':
  assert scenario=='restart' and id=='A' and attempt==1
  os._exit(71)
 if fault=='unknown':
  assert scenario=='unknown' and id=='A'
  with db:
   db.execute('BEGIN IMMEDIATE');db.execute("UPDATE task SET state='HOLD_UNKNOWN' WHERE id=?",(id,));log(db,id,'UNKNOWN_EFFECT','synthetic external-response-loss classification, no actual external effect')
  return {'started':True,'id':id,'outcome':'HOLD_UNKNOWN','state':state(db)}
 if fault:raise AssertionError('UNKNOWN_INJECTION')
 # Test-only controlled interleaving: A claims, then waits for fixture release;
 # B can complete independently. A join must remain ineligible until A verifies.
 if scenario=='parallel' and id=='A':
  until=time.monotonic()+10
  while not (P/'parallel.release').exists():
   if time.monotonic()>=until:raise ValueError('PARALLEL_FIXTURE_TIMEOUT')
   time.sleep(.02)
 value=actual(kind,db);encoded=h.canonical(value);sha=h.sha(encoded)
 with db:
  db.execute('BEGIN IMMEDIATE')
  assert db.execute('SELECT state,attempt FROM task WHERE id=?',(id,)).fetchone()==('RUNNING',attempt)
  # A concurrent explicit stop prevents acceptance and all new effects.
  if db.execute('SELECT stop FROM meta').fetchone()[0]:
   db.execute("UPDATE task SET state='CANCELLED' WHERE id=?",(id,));log(db,id,'STOP_REJECTED_COMMIT');return {'started':True,'id':id,'outcome':'STOP_REJECTED_COMMIT','state':state(db)}
  if kind=='archive':
   body=value['body'].encode();assert h.sha(body)==value['body_sha'];db.execute('INSERT INTO archive VALUES(?,?,?)',(id,body,value['body_sha']))
  db.execute('INSERT INTO effect VALUES(?,?,?)',(id,encoded,sha));db.execute("UPDATE task SET state='VERIFIED' WHERE id=?",(id,));log(db,id,'ACTUAL_VERIFIED',sha)
 return {'started':True,'id':id,'outcome':'VERIFIED','state':state(db),'sha':sha}
def drain(db):
 actions=[]
 # Bound by frozen finite job count + max retry; never create tasks or external permissions.
 for _ in range(len(F['scenarios'][state(db)['scenario']])*F['max_attempts']+1):
  if state(db)['decision']!='NEXT_READY':return {'actions':actions,'end':state(db)}
  a=step(db);actions.append(a)
 raise AssertionError('BOUND_EXHAUSTED')
def recover_fixture(db):
 # Test-only; caller independently observed exit 71. Not a generic external-side-effect recovery operation.
 with db:
  db.execute('BEGIN IMMEDIATE');assert state(db)['scenario']=='restart' and db.execute("SELECT state,attempt FROM task WHERE id='A'").fetchone()==('RUNNING',1)
  assert db.execute("SELECT count(*) FROM effect WHERE id='A'").fetchone()==(0,)
  db.execute("UPDATE task SET state='PENDING' WHERE id='A'");log(db,'A','REQUEUE_INTERNAL_AFTER_KNOWN_EXIT','exit71 before effect; pure local audit only')
 return state(db)
def dependency(db):
 with db:
  db.execute('BEGIN IMMEDIATE');assert state(db)['scenario']=='wait';db.execute("INSERT OR IGNORE INTO gate VALUES('dependency')");log(db,'dependency','LOCAL_FIXTURE_SIGNAL')
 return state(db)
def stop(db):
 with db:
  db.execute('BEGIN IMMEDIATE');db.execute('UPDATE meta SET stop=1');log(db,'owner','FIXTURE_STOP')
 return state(db)
if __name__=='__main__':
 op=sys.argv[1];path=pathlib.Path(sys.argv[2]);db=h.connection(path)
 try:
  if op=='init':init(db,sys.argv[3]);r=state(db)
  elif op=='status':r=state(db)
  elif op=='step':r=step(db,sys.argv[3] if len(sys.argv)>3 else None)
  elif op=='drain':r=drain(db)
  elif op=='recover_fixture':r=recover_fixture(db)
  elif op=='dependency':r=dependency(db)
  elif op=='stop':r=stop(db)
  else:raise AssertionError('UNSUPPORTED_OPERATION')
  print(json.dumps(r,sort_keys=True))
 finally:db.close()
