import pathlib,json,sqlite3,hashlib
P=pathlib.Path(__file__).parent;F=json.loads((P/'freeze.json').read_bytes());R=json.loads((P/'result.json').read_bytes());first=json.loads((P/'initial-result.json').read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
for n,h in F['pins'].items():assert sha((P/n).read_bytes())==h
expect={'normal':('CLOSED',3), 'parallel':('CLOSED',3), 'tool_failure':('CLOSED',2), 'archive':('CLOSED',3), 'wait':('CLOSED',3), 'restart':('CLOSED',2), 'unknown':('HOLD_UNKNOWN',0), 'approval':('BLOCKED_APPROVAL',1),'stop':('STOPPED',1)}
checks={}
for sc,(state,count) in expect.items():
 path=P/f'{sc}.db';d=sqlite3.connect(f'file:{path}?mode=ro',uri=True)
 assert d.execute('pragma integrity_check').fetchone()==('ok',)
 effects=d.execute('SELECT id,result,digest FROM effect ORDER BY id').fetchall()
 assert len(effects)==count and all(sha(v)==h for _,v,h in effects)
 assert [(i,h) for i,_,h in effects]==[tuple(x) for x in R['scenarios'][sc]['effects']]
 assert first['scenarios'][sc]['effects']==R['scenarios'][sc]['effects']
 journal=d.execute('SELECT id,action,detail FROM journal ORDER BY n').fetchall()
 assert [list(x) for x in journal]==R['scenarios'][sc]['journal']
 actuals=[i for i,a,_ in journal if a=='ACTUAL_VERIFIED']
 assert len(set(actuals))==len(actuals)==count
 assert R['scenarios'][sc]['final']['decision']==state
 if sc=='parallel':
  pos={(i,a):n for n,(i,a,_) in enumerate(journal)}
  assert pos['A','CLAIM']<pos['B','ACTUAL_VERIFIED']<pos['A','ACTUAL_VERIFIED']<pos['J','CLAIM']
  assert R['scenarios'][sc]['observations'][0]['join_blocked']['actions']==[]
 if sc=='tool_failure':assert ('A','ACTUAL_TOOL_EXIT','17; known no business effect') in journal
 if sc=='archive':
  body,h=d.execute('SELECT body,sha FROM archive').fetchone();assert sha(body)==h
  v=json.loads(d.execute("SELECT result FROM effect WHERE id='V'").fetchone()[0]);assert v['sha']==h
 if sc=='wait':assert ('dependency','LOCAL_FIXTURE_SIGNAL','') in journal
 if sc=='restart':assert ('A','REQUEUE_INTERNAL_AFTER_KNOWN_EXIT','exit71 before effect; pure local audit only') in journal and R['scenarios'][sc]['observations'][0]['actual_exit']==71
 if sc=='unknown':assert d.execute("SELECT state FROM task WHERE id='A'").fetchone()==('HOLD_UNKNOWN',)
 if sc=='approval':assert d.execute("SELECT state FROM task WHERE id='B'").fetchone()==('PENDING',)
 if sc=='stop':assert d.execute('SELECT stop FROM meta').fetchone()==(1,) and d.execute("SELECT state FROM task WHERE id='B'").fetchone()==('PENDING',)
 d.close();checks[sc]={'status':state,'verified_effects':count,'sqlite_sha256':sha(path.read_bytes())}
print(json.dumps({'status':'PASS_SCOPED_READ_ONLY_DB_AUDIT','source_pins':len(F['pins']),'scenarios':checks,'successful_effects':sum(x[1] for x in expect.values()),'first_retry_exact_semantic_effects':True,'actual_parallel_join_blocked':True,'native_host_wake':'NOT_RUN','model_selection':'NOT_RUN'},sort_keys=True))
