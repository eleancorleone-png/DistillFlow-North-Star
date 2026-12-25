"""DF-FR R25-P0 offline synthetic experiment. No production authorization."""
import base64
import gzip
import hashlib
import json
import platform
import re
import sqlite3
import tempfile
from copy import deepcopy
from datetime import datetime, timezone
from decimal import Decimal as D
from importlib.metadata import version
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

HERE = Path(__file__).resolve().parent
FREEZE = "7195e995bdff4690116e8025e9a507c9b94d694532985fd60acccaff1de78bf9"


def check(ok, label):
    if not ok:
        raise ValueError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(x):
    return json.dumps(x, ensure_ascii=True, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def invalid(_):
    raise ValueError("WIRE")


def unique(items):
    obj = dict(items)
    check(len(obj) == len(items), "WIRE")
    return obj


def policy(raw):
    return json.loads(raw, object_pairs_hook=unique, parse_constant=invalid, parse_float=invalid)


def read(name, expected):
    raw = (HERE / name).read_bytes()
    check(sha(raw) == expected, "INPUT:" + name)
    return raw


plan = policy(read("freeze.json", FREEZE))
inputs = {k: read(k, v["sha256"]) for k, v in plan["inputs"].items()}
schema = json.loads(inputs["a14"])
Draft202012Validator.check_schema(schema)
syntax = Draft202012Validator(schema)
legacy = Draft202012Validator(schema, format_checker=FormatChecker())
approved = plan["reference_without_content_hash"]
approved_digest = sha(canonical(approved))


def utc(t):
    check(isinstance(t, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", t), "TIME")
    return datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def qualify(raw, ctx):
    # Only the verifier supplies context and the independently pinned reference.
    try:
        a = policy(raw)
        c = policy(canonical(ctx))
    except (TypeError, ValueError):
        return "WIRE"
    if not isinstance(a, dict) or not isinstance(c, dict) or c.keys() != plan["context"].keys():
        return "STRUCTURE"
    if a.get("real_execution_authorized") is not False:
        return "LIVE"
    s = a.get("strategy")
    if not isinstance(s, dict):
        return "STRUCTURE"
    freq = s.get("decision_frequency_seconds")
    if type(freq) is not int or freq < 60:
        return "FREQUENCY"
    if not syntax.is_valid(a):
        return "STRUCTURE"
    claimed = a.pop("content_hash")
    digest = sha(canonical(a))
    if claimed != digest:
        return "HASH"
    if (a["epistemic_status"], a["lifecycle_status"]) != ("supported", "virtual_eligible"):
        return "STATUS"
    if a["evidence_refs"] != approved["evidence_refs"] or a["provenance"] != approved["provenance"]:
        return "EVIDENCE"
    if (a.get("review_refs") != [plan["review"]["id"]] or
            s.get("validation_record") != approved["strategy"]["validation_record"] or
            plan["review"]["decision"] != "ALLOW_SYNTHETIC_ONLY"):
        return "REVIEW"
    if any(s.get(k) != approved["strategy"][k] for k in ("risk_contract", "execution_model_refs")):
        return "CONTRACT"
    scope = a.get("validity_scope")
    if (scope != approved["validity_scope"] or s.get("qualification_scope") != ["synthetic"] or
            c["mode"] != "synthetic" or c["project"] != "DF-FR" or
            c["venue"] not in scope["venue"] or c["instrument"] not in scope["instruments"]):
        return "SCOPE"
    try:
        now, available, last = [utc(c[k]) for k in ("now", "available", "last")]
        created, qualified = utc(a["created_at"]), utc(plan["review"]["qualified"])
        start, end = utc(scope["valid_from"]), utc(scope["valid_until"])
    except (ValueError, TypeError, KeyError):
        return "TIME"
    if not (created <= qualified <= now and start <= now < end):
        return "WINDOW"
    if available > now:
        return "FUTURE"
    if (now-last).total_seconds() < freq:
        return "CADENCE"
    if type(c["capital"]) is not int or not scope["capital_min"] <= c["capital"] <= scope["capital_max"]:
        return "CAPACITY"
    # This experiment intentionally enrolls just one immutable cash control.
    if digest != approved_digest:
        return "UNBOUND"
    return "ALLOW_CASH"


def vectors():
    outcomes, reference = {}, {}
    for label, changes, expected in plan["vectors"]:
        x = {"a": deepcopy(approved), "c": deepcopy(plan["context"])}
        for path, value in changes.items():
            parts = path.split(".")
            dest = x
            for part in parts[:-1]:
                dest = dest[int(part)] if isinstance(dest, list) else dest[part]
            dest[parts[-1]] = value
        a = x["a"]
        a.setdefault("content_hash", sha(canonical(a)))
        actual = qualify(canonical(a), x["c"])
        check(label not in outcomes and actual == expected, (label, actual, expected))
        outcomes[label] = actual
        if label in ("r25_empty", "bad_date", "fast", "live", "cash"):
            reference[label] = legacy.is_valid(a)
    wire = [qualify(r, plan["context"]) for r in
            [b'{"k":1,"k":2}', b'{"k":NaN}', b'{"k":1.0}']]
    check(wire == ["WIRE"]*3, "wire")
    pool = [qualify(b"{}", plan["context"]), qualify(b"null", plan["context"])]
    decision = "ALLOW_CASH" if "ALLOW_CASH" in pool else "ABSTAIN"
    check(decision == "ABSTAIN", "empty pool")
    return dict(reasons=outcomes, schema_only=reference, wire=wire, no_eligible=decision)


def receipt_bindings():
    baseline = json.loads(inputs["r44"])["actual"]
    assets = json.loads(inputs["r47"])["actual_assets"]
    audit = json.loads(assets["receipt.json"]["utf8"])
    def bound(summary, ledger):
        return (summary, ledger) == (baseline["baseline_sha"], baseline["ledger_sha"])
    check(bound(baseline["recovered_sha"], baseline["ledger_sha"]), "FR044")
    diffs = {}
    for rec in audit["records"]:
        item = assets[rec["mode"]+"-result.json"]
        raw = item["utf8"].encode()
        obj = json.loads(raw)
        check(sha(raw) == item["sha256"] == rec["recovered_summary_sha"], "FR047 source")
        check(obj["task_id"] == audit["baseline_task"] and obj["ledger_sha"] == rec["ledger_sha"], "task")
        check(not bound(sha(raw), obj["ledger_sha"]), "FR047 substitution")
        diffs[rec["mode"]] = dict(binding="REJECT", totals_equal=obj["total"] == rec["baseline_total"])
    check(set(diffs) == {"swap", "duplicate_payload"} and diffs["swap"]["totals_equal"], "controls")
    return diffs


def decode(blob, expected):
    raw = gzip.decompress(base64.b64decode(blob.strip(), validate=True))
    check(sha(raw) == expected, "uncompressed source")
    return json.loads(raw)


def projection():
    r49, r51 = [json.loads(inputs[k]) for k in ("r49", "r51")]
    src = decode(json.loads(inputs["assets49"])["derived"]["base64"], r49["actual"]["result_sha256"])
    view = decode(inputs["projection"], r51["output_manifest"]["candidate/projection.json"]["raw_sha256"])
    def index(records):
        return {x["case_id"]: sha(canonical(x)) for x in records}
    trusted = index(src["cases"])
    check(len(trusted) == len(src["cases"]) == 156, "source ids")
    def match(records):
        return len(records) == len(trusted) and index(records) == trusted
    accounts = view["marked_equity_risk"]["accounts"]
    check(match(accounts), "projection binding")
    points = sum(len(x["equity_quote8"]) for x in accounts)
    check(points == 18876, "points")
    swapped = deepcopy(accounts)
    swapped[0]["case_id"], swapped[1]["case_id"] = swapped[1]["case_id"], swapped[0]["case_id"]
    check(not match(swapped) and not match(accounts[1:] + [accounts[1]]), "negative mapping")
    rows = list(map(json.loads, inputs["cases"].splitlines()))
    check(len(rows)==12 and rows[:-1] == view["funding_controls"]["cases"], "control mapping")
    return rows[:-1], dict(spot_accounts=len(trusted), points=points, controls=len(rows)-1,
                          swapped="REJECT", duplicate_id="REJECT")

def connection(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=FULL")
    return db


def closure(graph, denied, node, stack=()):
    if node in stack or node not in graph:
        return "BROKEN"
    if node in denied:
        return "REVOKED"
    for parent in graph[node]:
        result = closure(graph, denied, parent, stack+(node,))
        if result != "OK":
            return result
    return "OK"


def resume(db, raw, ctx, epoch, job):
    with db:
        db.execute("BEGIN IMMEDIATE")
        current, denied = db.execute("SELECT epoch,denied FROM authority").fetchone()
        if type(epoch) is not int or epoch < 1 or type(current) is not int:
            return "BAD_EPOCH"
        if current != epoch:
            return "STALE"
        decision = qualify(raw, ctx)
        if decision != "ALLOW_CASH":
            return decision
        state = closure(plan["review"]["parents"], json.loads(denied), approved["asset_id"])
        if state != "OK":
            return state
        db.execute("INSERT INTO admitted VALUES(?,?)", (job, epoch))
        return decision


def revocation(path):
    db = connection(path)
    db.executescript("""CREATE TABLE authority(epoch INTEGER,denied TEXT);
        INSERT INTO authority VALUES(1,'[]');
        CREATE TABLE admitted(job TEXT NOT NULL PRIMARY KEY, epoch INTEGER);""")
    raw = canonical(dict(approved, content_hash=approved_digest))
    ctx = plan["context"]
    queued = db.execute("SELECT epoch FROM authority").fetchone()[0]
    check(resume(db,raw,ctx,queued,"positive")=="ALLOW_CASH", "queue control")
    db.close()
    writer = connection(path)
    with writer:
        writer.execute("UPDATE authority SET epoch=2,denied=?", (json.dumps(["r49"]),))
    writer.close()
    db = connection(path)
    results = [resume(db,raw,ctx,i,"queued") for i in (queued,2)]
    g = plan["review"]["parents"]
    results.extend([closure(dict(g,costs=["rules"]),[],approved["asset_id"]),
                    closure(dict(g,costs=["absent"]),[],approved["asset_id"])])
    check(results==["STALE","REVOKED","BROKEN","BROKEN"], "revocation")
    check(db.execute("SELECT job,epoch FROM admitted").fetchall()==[("positive",1)], "unexpected effect")
    db.close()
    return dict(reopen=results, revoked_effects=0)


def expected_post(account):
    # Closed replay allowlist derived from the pinned oracle log, never from the caller.
    if type(account) is not int or not 0 <= account < len(plan["expected_holds"]):
        return None
    if plan["expected_holds"][account] is not None:
        return None
    source = inputs["cases"]
    check(sha(source) == plan["inputs"]["cases"]["sha256"], "posting source")
    record = json.loads(source.splitlines()[account])
    t = record["actual"]
    if t["hold"] is not None or len(t["funding_events"]) != 1:
        return None
    event = t["funding_events"][0]
    if event["ack"] is not True or event["offset"] != 180:
        return None
    micros = D(event["value"]) * 10**6
    check(micros == int(micros), "posting precision")
    return canonical(dict(micros=int(micros),source=sha(source),row=account,record=sha(canonical(record))))


def post(db, account, payload):
    expected = expected_post(account)
    if expected is None:
        return "INELIGIBLE"
    if type(payload) is not dict or type(payload.get("micros")) is not int:
        return "INVALID"
    try:
        data = canonical(payload)
    except (ValueError, TypeError):
        return "INVALID"
    if data != expected:
        return "CONFLICT"
    key = canonical(["DF-FR","FR050",account,"SIM","SYN-PERP","one-way",180,"funding"])
    with db:
        db.execute("BEGIN IMMEDIATE")
        old = db.execute("SELECT data FROM effect WHERE k=?", (key,)).fetchone()
        if old is not None:
            return "RETRY" if old[0] == data else "CONFLICT"
        db.execute("INSERT INTO effect VALUES(?,?,?)", (key,data,payload["micros"]))
        db.execute("UPDATE wallet SET balance=balance+?,n=n+1 WHERE account=?", (payload["micros"],account))
        check(db.execute("SELECT changes()").fetchone()==(1,), "missing wallet")
        return "POSTED"


def funding(path, rows):
    check(json.loads(inputs["r50"])["case_log"]["sha256"] == sha(inputs["cases"]), "FR050 log")
    db = connection(path)
    db.executescript("""CREATE TABLE effect(k BLOB NOT NULL PRIMARY KEY,data BLOB NOT NULL,micros INTEGER);
        CREATE TABLE wallet(account INTEGER PRIMARY KEY,balance INTEGER NOT NULL,n INTEGER NOT NULL);""")
    effects, holds, wallets = {}, {}, {}
    for i,row in enumerate(rows):
        c, t = row["case"],row["actual"]
        u,v = t["fills"]
        direction = {"BUY":1,"SELL":-1}[u["side"]]
        check(c["sign"]==direction and v["side"]!=u["side"], "side")
        fee = sum(D(x["commission"]) for x in (u,v))
        pnl = direction * (D(v["price"])-D(u["price"])) * D(v["qty"])
        start = (D(10000)+pnl-fee)*10**6
        check(start == int(start), "precision")
        with db:
            db.execute("INSERT INTO wallet VALUES(?,?,0)", (i,int(start)))
        wallets[i] = D(t["wallet"])*10**6
        hold = t["hold"]
        check(hold==plan["expected_holds"][i], "hold reason")
        if hold is not None:
            check(not t["funding_events"], "hold posted")
            holds[c["mode"]] = hold
            continue
        check(len(t["funding_events"])==1 and t["index"].startswith("(Decimal('900.0')"), "index")
        event = t["funding_events"][0]
        qty = direction*(D(u["qty"])-D(v["qty"]))
        amount = -qty * 900 * D(c["rate"])
        check(event["offset"]==180 and event["ack"] is True and D(event["value"])==amount
              and D(event["qty"])==qty and amount*10**6==int(amount*10**6), "flow")
        payload = dict(micros=int(amount*10**6),source=sha(inputs["cases"]),row=i,record=sha(canonical(row)))
        effects[i] = payload
        check(post(db,i,payload)=="POSTED", "first")
    db.close()
    db = connection(path)
    for i,p in effects.items():
        check(post(db,i,p)=="RETRY", "retry")
        check(post(db,i,dict(p,source="different"))=="CONFLICT", "source conflict")
        check(post(db,i,dict(p,micros=p["micros"]+1))=="CONFLICT", "amount conflict")
    actual = db.execute("SELECT account,balance,n FROM wallet ORDER BY account").fetchall()
    check(len(actual)==11 and len(holds)==6 and len(effects)==5, "counts")
    for i,balance,count in actual:
        check(balance==wallets[i] and count==int(i in effects), "wallet")
    check(db.execute("SELECT COUNT(*) FROM effect").fetchone()==(5,), "effect count")
    db.close()
    return dict(holds=holds,posted_micros=[p["micros"] for p in effects.values()],
                wallets_checked=len(actual),retries=len(effects),conflicts=2*len(effects),
                hold_postings=sum(n for i,_,n in actual if i not in effects))


def run():
    with tempfile.TemporaryDirectory() as tmp:
        rows, join = projection()
        return dict(scope="SYNTHETIC_ONLY",freeze=FREEZE,approved_sha256=approved_digest,
                    python=platform.python_version(),jsonschema=version("jsonschema"),sqlite=sqlite3.sqlite_version,
                    assets=vectors(),FR047=receipt_bindings(),FR051=join,
                    revoke=revocation(Path(tmp)/"revoke.db"),
                    FR050=funding(Path(tmp)/"effects.db",rows))


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
