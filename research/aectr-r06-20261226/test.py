import pathlib,sys,subprocess,json,sqlite3
P=pathlib.Path(__file__).parent;scenarios=['normal','parallel','tool_failure','archive','wait','restart','unknown','approval','stop']
def cmd(op,db,*args):return [sys.executable,str(P/'finite.py'),op,str(db),*args]
def run(op,db,*args):return json.loads(subprocess.check_output(cmd(op,db,*args),text=True))
def actual_ids(r):return [x['id'] for x in r['actions']]
out={}
for scenario in scenarios:
 db=P/f'{scenario}.db';run('init',db,scenario);a=[]
 if scenario=='normal':
  r=run('drain',db);assert actual_ids(r)==['A','B','C'] and r['end']['decision']=='CLOSED';a=[r]
 elif scenario=='parallel':
  jobs=[subprocess.Popen(cmd('step',db),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True) for _ in range(2)]
  import time
  deadline=time.monotonic()+8
  while True:
   observed=run('status',db)
   if observed['tasks']['A']=='RUNNING' and observed['tasks']['B']=='VERIFIED':break
   assert time.monotonic()<deadline
   time.sleep(.02)
  blocked=run('drain',db)
  assert blocked['actions']==[] and blocked['end']['decision']=='WAIT_RUNNING' and blocked['end']['tasks']['J']=='PENDING'
  (P/'parallel.release').touch(exist_ok=False)
  aa=[]
  for j in jobs:
   s,e=j.communicate(timeout=15);assert j.returncode==0 and not e;aa.append(json.loads(s))
  assert {x['id'] for x in aa}=={'A','B'} and all(x['outcome']=='VERIFIED' for x in aa)
  r=run('drain',db);assert actual_ids(r)==['J'] and r['end']['decision']=='CLOSED';a=[{'observed_between_parallel_branches':observed,'join_blocked':blocked}]+aa+[r]
 elif scenario=='tool_failure':
  r=run('step',db,'tool_fail');assert r['outcome']=='KNOWN_FAILURE_RETRY_READY' and r['state']['effects']==0
  s=run('drain',db);assert actual_ids(s)==['A','B'] and s['end']['decision']=='CLOSED';a=[r,s]
 elif scenario=='archive':
  r=run('step',db);assert r['id']=='A'
  # A real separate process commits the archive and its response is discarded.
  p=subprocess.run(cmd('step',db),stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,timeout=15);assert p.returncode==0 and not p.stderr
  s=run('status',db);assert s['tasks']['R']=='VERIFIED' and s['ready']==['V']
  q=run('drain',db);assert actual_ids(q)==['V'] and q['end']['decision']=='CLOSED';a=[r,{'archive_response_discarded':True,'state':s},q]
 elif scenario=='wait':
  r=run('drain',db);assert actual_ids(r)==['A'] and r['end']['decision']=='WAIT_ON_DEPENDENCY'
  assert run('drain',db)['actions']==[]
  gate=run('dependency',db);assert gate['ready']==['B']
  q=run('drain',db);assert actual_ids(q)==['B','C'] and q['end']['decision']=='CLOSED';a=[r,gate,q]
 elif scenario=='restart':
  p=subprocess.run(cmd('step',db,'crash'),capture_output=True);assert p.returncode==71
  s=run('status',db);assert s['decision']=='WAIT_RUNNING' and s['effects']==0
  z=run('recover_fixture',db);assert z['decision']=='NEXT_READY'
  r=run('drain',db);assert r['end']['decision']=='CLOSED' and actual_ids(r)==['A','B'];a=[{'actual_exit':71,'state':s},z,r]
 elif scenario=='unknown':
  s=run('step',db,'unknown');assert s['state']['decision']=='HOLD_UNKNOWN'
  r=run('drain',db);assert r['actions']==[] and r['end']['effects']==0;a=[s,r]
 elif scenario=='approval':
  r=run('drain',db);assert actual_ids(r)==['A'] and r['end']['decision']=='BLOCKED_APPROVAL';a=[r]
 elif scenario=='stop':
  s=run('step',db);assert s['id']=='A' and s['state']['decision']=='NEXT_READY'
  z=run('stop',db);r=run('drain',db);assert r['actions']==[] and r['end']['effects']==1 and r['end']['decision']=='STOPPED';a=[s,z,r]
 with sqlite3.connect(f'file:{db}?mode=ro',uri=True) as read:
  assert read.execute('pragma integrity_check').fetchone()==('ok',)
  journal=read.execute('SELECT id,action,detail FROM journal ORDER BY n').fetchall()
  effects=read.execute('SELECT id,digest FROM effect ORDER BY id').fetchall()
  assert len({x[0] for x in effects})==len(effects)
 out[scenario]={'observations':a,'final':run('status',db),'journal':journal,'effects':effects}
print(json.dumps({'status':'PASS_SCOPED_FINITE_LOCAL_CONTINUATION','scenarios':out,'host_wake':'NOT_RUN','model_decision':'NOT_RUN'},sort_keys=True))
