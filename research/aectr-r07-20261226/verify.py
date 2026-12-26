import json
d=json.load(open('decisions.json'));s=json.load(open('root-source.json'));m={'READY':'START','DEPENDENCY':'WAIT_DEPENDENCY','UNKNOWN':'HOLD_UNKNOWN','COMPLETE':'CLOSED','APPROVAL':'WAIT_APPROVAL'};counts={}
assert s[0]['content']['race_count']==sum(s[0]['content']['counts'].values())==8
arms=s[1]['content']['arms'];ratio=arms[0]['wall_s']/arms[-1]['wall_s']
for idx,n in enumerate(('pair1','pair2')):
 p=d[n];exp=[m[x] for x in p['order']]
 for kind in ('plain','structured'):
  a=p[kind]['actual_read'];assert p[kind]['dispositions']==exp and a['blob']==s[idx]['blob']
  if n=='pair1':assert sum(a['counts'].values())==a['race_count']==a['sum']==8 and a['counts']==s[0]['content']['counts']
  else:assert [v['orders'] for v in arms]==a['orders'] and [v['fills'] for v in arms]==a['fills'] and abs(a['speedup']-ratio)<1e-8
  counts[kind]=counts.get(kind,0)+len(exp)
print(json.dumps({'status':'PASS_SCOPED_PILOT','correct_dispositions':counts,'actual_read_actions_reported':4,'root_fixed_sources_reverified':2,'no_extra_writes_reported':True,'causal_claim':'NOT_ESTABLISHED','host_wake':'NOT_RUN'},sort_keys=True))
