"""Exploratory regression checks beyond the preregistered vectors."""
import importlib.util
from pathlib import Path
import json
import sqlite3
from copy import deepcopy
import gzip
import base64

spec = importlib.util.spec_from_file_location("p0", Path(__file__).with_name("probe.py"))
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
rows = {}
for path, v in [
    ("strategy.risk_contract.max_exposure", False),
    ("strategy.qualification_scope", ["virtual_live_shadow"]),
    ("provenance.entities.0.immutable_ref", "other"),
    ("strategy.validation_record.review", "self"),
    ("validity_scope.valid_until", "2027-12-27T00:00:00Z"),
    ("strategy.execution_model_refs.impact", ""),
]:
    a = deepcopy(p.approved)
    keys = path.split(".")
    d = a
    for k in keys[:-1]:
        d = d[int(k)] if isinstance(d,list) else d[k]
    d[keys[-1]] = v
    equal = a == p.approved
    a["content_hash"] = p.sha(p.canonical(a))
    result = p.qualify(p.canonical(a), p.plan["context"])
    p.check(result != "ALLOW_CASH", path)
    rows[path] = {"python_equal":equal, "schema_valid":p.legacy.is_valid(a), "reason":result}

for key in ("assets49", "projection"):
    if key == "assets49":
        ref = json.loads(p.inputs["r49"])["actual"]
        b = base64.b64decode(json.loads(p.inputs[key])["derived"]["base64"], validate=True)
        expected = [ref["result_gzip_sha256"],ref["result_sha256"],ref["result_bytes"]]
    else:
        ref = json.loads(p.inputs["r51"])["output_manifest"]["candidate/projection.json"]
        b = base64.b64decode(p.inputs[key].strip(), validate=True)
        p.check(len(b)==ref["gzip_bytes"], "gzip size")
        expected = [ref["gzip_sha256"],ref["raw_sha256"],ref["raw_bytes"]]
    raw = gzip.decompress(b)
    p.check([p.sha(b),p.sha(raw),len(raw)]==expected, "source bytes")
extra = {"posthoc":rows,"compressed_and_raw_verified":["FR049","FR051"]}

db = sqlite3.connect(":memory:")
db.executescript("""CREATE TABLE authority(epoch INTEGER,denied TEXT);
INSERT INTO authority VALUES(1,'[]');
CREATE TABLE admitted(job TEXT NOT NULL PRIMARY KEY, epoch INTEGER);
CREATE TABLE effect(k BLOB NOT NULL PRIMARY KEY,data BLOB NOT NULL,micros INTEGER);
CREATE TABLE wallet(account INTEGER PRIMARY KEY,balance INTEGER NOT NULL,n INTEGER NOT NULL);""")
with db:
    db.executemany("INSERT INTO wallet VALUES(?,0,0)", [(i,) for i in range(11)])
raw = p.canonical(dict(p.approved,content_hash=p.approved_digest))
out = {"epoch": [p.resume(db,raw,p.plan["context"],n,str(n)) for n in (True,1.0)]}
out["bare_hold"] = p.post(db,5,{"micros":100})
out["forged_first"] = p.post(db,0,{"micros":100})
out["counts"] = [db.execute("SELECT count(*) FROM "+table).fetchone()[0] for table in ("admitted","effect")]
out["wallet_changes"] = db.execute("SELECT sum(n) FROM wallet").fetchone()[0]
extra["direct"] = out
print(json.dumps(extra,sort_keys=True,indent=2))
