# R11 — real X06-B evidence restoration across read-only seat and cloud interruption
R10's X06-B read-only execution seat had supplied per-case compact telemetry and original 6-line JSONL digests; root archived a transcribed compact receipt while its cloud availability changed. This is a real evidence handoff, not a synthetic new task or an agent wake test.

Fixed DF-FR input: X06-B commit 6c2f44820a092d5864310958710daa12db50aeeb, receipt blob 10eef04b9bea791f2460dfc1e2cc7340e3664192; reproduction source blob 8c474cf67f2cf9e7c57effba264391bdc92cb0d4. X06-A fixed commit e6e67c58af319a54f0193ff3eaccb9d21a1f7fb8, result blob 49c2d56549e14ef5f82f9ef58071449590a10ab9; exact source bytes SHA256 cc19351881bbb7e930500342dc0e37fbcc409fb9dfc5940c3823da4ee5a3a154.

Initial actual independent Python reconstruction: lines 0,1,3,4,5 exact, arm2 mismatch b5707866d96ef2dc80af1347206a996aaa2625bf88a240487cf1d4ac45fbb144 vs 39f15c28bf45114290ea195c449ef3cfaca782cb58932238336f38da4e223c1c; six LF lines 29779 bytes SHA 0a133793c868eb7a3d358a1c8cf2262769af858a0efe1bce472f5aa07197b286. Independent JS reproduced same discrepancy. Internal performance means were still consistent; not sufficient for original integrity. No guessed number, no native engine rerun.

Original measurement seat separately re-read actual previous tool output and provided entire original arm2 line with exact case0 native_s 3.941764796000001. Root's transcribed value 3.9417647960000015 contained an extra digit. The separate restoration seat ran the same Python reconstruction with only this source-backed correction: 6/6 line SHA match, 29778 bytes, exact original six-line SHA bfaa8313ea27e9f0e99e42bdf7329bb2e440d641ed65b7b0e823a9a131263b29. Original discrepancy preserved, additive DF-FR correction at https://github.com/eleancorleone-png/DF-FR/blob/d8e6509a5c8a29c2b5d66d604a87c90dc0091d69/research/df-fr-x06b-20261226/receipt-correction-r11.json .

Reproduction (public fixed receipt and original X06-A result bytes as parameters; no engine execution). Apply correction only when passing --correct, otherwise preserve original initial negative:
```python
import hashlib,json,sys,pathlib
p=json.loads(pathlib.Path(sys.argv[1]).read_bytes())
raw=pathlib.Path(sys.argv[2]).read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(raw)==p['source_pins_sha256']['result.json']
if '--correct' in sys.argv[3:]:
    assert p['arms'][2][0]==2 and p['arms'][2][8][0][0]==0 and p['arms'][2][8][0][2]==3.9417647960000015
    p['arms'][2][8][0][2]=3.941764796000001
fixed=json.loads(raw)['arms'][0]['cases']
lines=[]
for vals in p['arms']:
    arm,w,wall,cpu,rss,active,samples,miss,ct=vals
    cases=[]
    for i,outer,native,peak in ct:
        out=dict(fixed[i]); del out['outer_s']; del out['exit_code']
        out['native_s']=native; out['peak_rss_kib']=peak
        cases.append(dict(index=i,exit_code=0,outer_s=outer,stderr='',case_output=out,exact_fixed_semantics=True))
    row=dict(type='arm',arm=arm,workers=w,wall_s=wall,child_cpu_s=cpu,child_cpu_s_per_wall_s=cpu/wall,aggregate_worker_rss_sampled_peak_kib=rss,peak_active_workers=active,sample_count=samples,missing_worker_observations=miss,cases=cases)
    line=json.dumps(row,sort_keys=True); lines.append(line)
    h=sha(line.encode()); print(arm,h,h==p['reported_original_line_sha256'][arm])
data=('\n'.join(lines)+'\n').encode()
print('six_line_sha',sha(data),'expected',p['reported_original_jsonl_sha256'],'bytes',len(data))
```

Engineering decision: for actual results, hand off canonical original bytes or an authorized readback location plus original digest and semantic summary, not human/model copied float telemetry alone. Verify actual artifact integrity before accepting the handoff; record a discrepancy as HOLD and correct only using original source. Retain prior receipt unchanged. This is actual cross-seat evidence restoration, not proof of autonomous native host wake, unlimited work continuity, or formal financial acceptance. No additional timer, service, credentials, cost, or privileges.
