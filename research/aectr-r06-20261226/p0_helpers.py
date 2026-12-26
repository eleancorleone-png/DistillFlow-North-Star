import json,hashlib,re,sqlite3
from datetime import datetime,timezone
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

def utc(t):
    check(isinstance(t, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z", t), "TIME")
    return datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)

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
