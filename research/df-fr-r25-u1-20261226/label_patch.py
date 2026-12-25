"""Scoped FR051 static candidate label refinement. No publication."""
from pathlib import Path
from hashlib import sha256
from html.parser import HTMLParser
import json
def sha(b):return sha256(b).hexdigest()
root=Path(__file__).resolve().parent
source=(root/'index.html').read_bytes()
projection=(root/'projection.json').read_bytes()
assert sha(source)=='3f96bebeeaa20e144417cc8f2a234f4a6f9b9e887a54a333251bc4e07e1235bf'
assert sha(projection)=='6c27c3c5f66be91537dbc38e914c7324e0ae13b3af9937de179a60af264dd876'
edits=[
('分钟标记含预热、成交后费用，不含最终强制平仓；','分钟标签 t 对应已闭合分钟的收盘标签，模拟成交在 t+1ms；曲线为成交后含费的标记净值，并非该时点可实际成交的价格。每户121点含初始点和5个预热点，不含最终强制平仓；'),
('主方向/费率组 4 · 重复费率控制 1 · 拒绝结算反例 6','11 项合成机制测试：方向/费率组 4 项及重复费率控制 1 项实际各有一次合成分录；6 项是预期拒绝，均无资金分录。拒绝不代表市场费率为零，也不算结算成功。')
]
candidate=source
for old,new in edits:
    a,b=old.encode(),new.encode()
    assert candidate.count(a)==1
    candidate=candidate.replace(a,b)
for old,new in reversed(edits):
    assert candidate.count(new.encode())==1
    candidate=candidate.replace(new.encode(),old.encode())
assert candidate==source
candidate=source
for old,new in edits:candidate=candidate.replace(old.encode(),new.encode())
class Inspect(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.risk=[];self.funding=[];self.entries=[];self.capture=None
    def handle_starttag(self,tag,attrs):
        d=dict(attrs); self.entries.append((tag,attrs))
        if 'id' in d:self.ids.append(d['id'])
        if 'data-risk-case-id' in d:self.risk.append(d['data-risk-case-id'])
        if 'data-funding-mode' in d:self.funding.append(d['data-funding-mode'])
    def handle_endtag(self,tag):self.entries.append(('/'+tag,[]))
def inspect(b):
    p=Inspect();p.feed(b.decode());return p
a,b=inspect(source),inspect(candidate)
assert a.entries==b.entries
assert len(b.ids)==len(set(b.ids))==20
assert a.risk==b.risk and len(set(b.risk))==156
assert a.funding==b.funding and len(b.funding)==11
assert (root/'index.html').read_bytes()==source and (root/'projection.json').read_bytes()==projection
(root/'index-label-candidate.html').write_bytes(candidate)
print(json.dumps({'status':'PASS_SCOPED_STATIC_TEXT_ONLY','original_html_sha':sha(source),'candidate_html_sha':sha(candidate),'projection_sha':sha(projection),'two_exact_reversible_edits':True,'all_tags_and_attributes_exact':True,'dom_ids':20,'risk_accounts':156,'funding_controls':11,'browser':'NOT_RUN','deployment':'NOT_DONE','formal_m11':'HOLD'},sort_keys=True))
