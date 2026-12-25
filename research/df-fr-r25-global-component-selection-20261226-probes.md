# DF-FR R25 离线复核附录

2026-12-26 · 仅限已公开的合成材料。以下是独立研究用的最小复现文本，不接入产品或网络。只在临时目录运行。逐份按固定 Git 提交取文件原始字节，以链接文字作为本地文件名，保留换行与编码。

- [a14](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/schemas/research-asset-contract-v0.1.json)
- [assets49](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-049/metrics-result-assets.json)
- [projection](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-051/projection.gz.b64)
- [cases](https://github.com/eleancorleone-png/DistillFlow/blob/0c88639fd806310ad6062f75fa96af41690889a3/research/financial-lab/DF-FR-050/native-cases.jsonl)

将下方代码保存为 probe.py，使用与[机器清单](./df-fr-r25-global-component-selection-20261226-evidence.json)中 synthetic_probe 相同的环境，执行 `python probe.py`（无参数）。不能用命令行的内部子进程参数传入已有数据库。脚本从固定材料读取合成事件，用临时 SQLite 文件检验进程退出，临时文件自动清理。未安装的格式校验器会影响结果。若新环境已校验 date-time，最后一项应由 true 变为 false。清单是环境记录，不保证能在所有平台安装。

## 实测标准输出

两次独立调用的 stdout 经 cmp 比较一致。数组依次为四个样本能否通过结构校验（空证据且已证伪、自报允许实盘、59 秒、非法创建时间）。WAL 的 before 和 after 依次给出重试、同键异额、整数余额、水位、效果行数，金额单位为千分之一虚拟记账单位。此处只验证一个简化键、两种退出点、无并发的单写路径。真实产品应对规范化完整载荷作冲突检查。

```json
{
  "audit": {
    "W1_bps": 13.5,
    "accounts": 156,
    "asof": [
      0,
      1
    ],
    "correlation": 1,
    "holds": 6,
    "points": 18876,
    "wallets": 11
  },
  "contract": {
    "accepted_in_order_empty_live_59s_badtime": [
      true,
      false,
      false,
      true
    ],
    "date_time_registered": false
  },
  "packages": {
    "attrs": "26.1.0",
    "jsonschema": "4.26.0",
    "jsonschema-specifications": "2025.9.1",
    "numpy": "2.3.5",
    "pandas": "2.2.3",
    "referencing": "0.37.0",
    "rpds-py": "2026.6.3",
    "scipy": "1.17.0",
    "typing-extensions": "4.16.0"
  },
  "python": "3.12.16",
  "sqlite": "3.55.0",
  "wal": {
    "after": [
      "same",
      "conflict",
      9999946,
      1,
      1
    ],
    "before": [
      "new",
      "conflict",
      9999946,
      1,
      1
    ]
  }
}
```

## 可复现文本

```python
"""R25 offline research probes. Use only the fixed synthetic inputs listed in the report."""
import base64, gzip, hashlib, json, os, platform, sqlite3, subprocess, sys, tempfile
from decimal import Decimal as D
from fractions import Fraction as F
from importlib.metadata import version
from pathlib import Path

def need(x):
    if not x:
        raise ValueError("R25 evidence mismatch")

def checked(data, expected):
    need(hashlib.sha256(data).hexdigest() == expected)
    return data

def apply(db, amount, crash):
    c = sqlite3.connect(db)
    c.execute("PRAGMA synchronous=FULL")
    c.execute("BEGIN IMMEDIATE")
    old = c.execute("SELECT amount FROM effect WHERE id='one-boundary'").fetchone()
    if old is not None:
        c.rollback()
        return "same" if old == (amount,) else "conflict"
    c.execute("INSERT INTO effect VALUES('one-boundary',?)", (amount,))
    c.execute("UPDATE state SET bal=bal+?, cursor=cursor+1", (amount,))
    if crash == "before":
        os._exit(31)
    c.commit()
    if crash == "after":
        os._exit(32)
    return "new"

def recovery():
    result = {}
    with tempfile.TemporaryDirectory() as td:
        for phase in ["before","after"]:
            db = str(Path(td) / phase)
            c = sqlite3.connect(db)
            need(c.execute("PRAGMA journal_mode=WAL").fetchone()[0] == "wal")
            c.executescript("""CREATE TABLE effect(id TEXT PRIMARY KEY NOT NULL, amount INTEGER NOT NULL);
                CREATE TABLE state(bal INTEGER,cursor INTEGER);
                INSERT INTO state VALUES(10000000,0);""")
            c.close()
            p = subprocess.run([sys.executable, __file__, db, phase], timeout=20)
            need(p.returncode == {"before":31,"after":32}[phase])
            retry = apply(db,-54,"retry")
            need(retry == ("new" if phase=="before" else "same"))
            need(apply(db,-66,"retry")=="conflict")
            c = sqlite3.connect(db)
            row = c.execute("SELECT bal,cursor,(SELECT count(*) FROM effect) FROM state").fetchone()
            need(row==(9999946,1,1) and c.execute("PRAGMA integrity_check").fetchone()==("ok",))
            c.close()
            result[phase]=[retry,"conflict",*row]
    return result

def contract():
    from jsonschema import Draft202012Validator as V, FormatChecker
    schema=json.loads(checked(Path("a14").read_bytes(),"b1131ed2668cb0f1f5ff89d5febae52c705e5cc971d4bc81583de97efe0a83db"))
    V.check_schema(schema)
    fmt=FormatChecker()
    v=V(schema,format_checker=fmt)
    s=dict(strategy_interface="",code_ref="",dependency_lock_ref="",parameter_set_ref="",
           decision_frequency_seconds=60,market_scope={},regime_scope={},capacity_scope={},
           execution_model_refs={},risk_contract={},validation_record={},qualification_scope=[])
    x=dict(asset_id="counterexample",asset_type="executable_strategy",schema_version="0.1",
           asset_version="1",created_at="2026-12-25T00:00:00Z",project_scope="DF-FR",
           epistemic_status="falsified",lifecycle_status="shadow_eligible",title="counterexample",
           provenance=dict(entities=[],activities=[],agents=[],relations=[]),evidence_refs=[],
           limitations=[],content_hash="0"*64,real_execution_authorized=False,validity_scope={},strategy=s)
    answers=[v.is_valid(a) for a in (x,dict(x,real_execution_authorized=True),
             dict(x,strategy=dict(s,decision_frequency_seconds=59)),dict(x,created_at="bad"))]
    need(answers[:3]==[True,False,False])
    return {"date_time_registered":"date-time" in fmt.checkers,"accepted_in_order_empty_live_59s_badtime":answers}

def audit():
    import numpy as np, pandas as pd
    from scipy.stats import wasserstein_distance
    src=json.loads(Path("assets49").read_bytes())["derived"]["base64"]
    a=json.loads(checked(gzip.decompress(base64.b64decode(src)),
      "348068b33e70fff83dc31330c0a9f386502722dda57769043324f1a29f622984"))["cases"]
    b=json.loads(checked(gzip.decompress(base64.b64decode(Path("projection").read_bytes())),
      "6c27c3c5f66be91537dbc38e914c7324e0ae13b3af9937de179a60af264dd876"))
    rows=list(map(json.loads,checked(Path("cases").read_bytes(),
      "85e78cc4f5c81107a730c28a91e75a1348b0ab4a61b363f2c5a89de0a71aeef5").splitlines()))[:-1]
    need(len(a)==len(set(x["case_id"] for x in a))==156 and a==b["marked_equity_risk"]["accounts"])
    need(len(rows)==11 and rows==b["funding_controls"]["cases"])
    points=0
    for x in a:
        y=x["equity_quote8"]
        need(len(y)==len(x["time_ms"])==121 and min(y)>0)
        points+=len(y)
        for k,z in [("net_return_exact",F(y[-1],y[0])-1),
                    ("max_drawdown_exact",max(1-F(t,max(y[:i+1])) for i,t in enumerate(y)))]:
            need(z==F(x[k]["numerator"],x[k]["denominator"]))
    holds=0
    for r in rows:
        t=r["actual"]
        u,v=t["fills"]
        sign=1 if u["side"]=="BUY" else -1
        need(sign==r["case"]["sign"] and u["side"]!=v["side"])
        fee=sum(D(f["commission"]) for f in [u,v])
        pnl=sign*(D(v["price"])-D(u["price"]))*D(v["qty"])
        q=sign*(D(u["qty"])-D(v["qty"]))
        if t["hold"]:
            holds+=1
            need(t["funding_events"]==[])
            cash_delta=D(0)  # no posting. Rate and qualification stay unknown.
        else:
            need(t["index"].startswith("(Decimal('900.0')") and t["mark"].startswith("(Decimal('1100.0')"))
            cash_delta=-q*900*D(r["case"]["rate"])
            need(len(t["funding_events"])==1 and cash_delta==D(t["funding_events"][0]["value"]))
            need(abs(cash_delta+q*1100*D(r["case"]["rate"]))==D(".012"))
        need(D(10000)+pnl-fee+cash_delta==D(t["wallet"]))
    need(holds==6)
    # Same direction at two scales. Shape-only retrieval misses absolute risk.
    z=np.array([1,-1,2,-2],dtype=float)
    corr=float(np.corrcoef(z,z*10)[0,1])
    gap=float(wasserstein_distance(z,z*10))
    out=pd.merge_asof(pd.DataFrame({"t":[60,120]}),pd.DataFrame({"t":[50,61],"v":[0,1]}),
                      on="t",direction="backward").v.tolist()
    need(abs(corr-1)<1e-12 and gap==13.5 and out==[0,1])
    return dict(accounts=len(a),points=points,wallets=len(rows),holds=holds,
                correlation=round(corr,10),W1_bps=gap,asof=out)

if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[2] in ("before","after"):
        apply(sys.argv[1],-54,sys.argv[2])
        raise RuntimeError("unexpected state")
    print(json.dumps(dict(python=platform.python_version(),sqlite=sqlite3.sqlite_version,
          packages={p:version(p) for p in ["jsonschema","attrs","rpds-py","referencing",
           "jsonschema-specifications","typing-extensions","numpy","pandas","scipy"]},
          contract=contract(),audit=audit(),wal=recovery()),sort_keys=True,indent=2))
```
