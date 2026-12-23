"""Materialize the reviewed public-only MCP pilot from exact pinned inputs.
No network, secrets, subprocess, service provisioning, or server launch.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sqlite3

PINS = {
 "server_readonly_guarded.py": ("a153dd64a8765fd3fa416002c6e95778e1f0dcd0dc1366bfefdc053f3c34f8ad", 65536),
 "requirements.lock": ("0d4d137f09c04505a82032ae28efe89a10f721e5acde7d4700db280c15350a4a", 100000),
 "public.md": ("e64d4240b1eb0abc0b8db22b378c4b2997b30e80b874529e03fbba562f2458f8", 3077),
}
NAME = "tunnel-pilot-public.md"
def sha(data): return hashlib.sha256(data).hexdigest()

def prepare(source: Path, destination: Path):
    if destination.exists() or destination.is_symlink():
        raise ValueError("destination must not exist")
    inputs = {}
    for name,(expected,limit) in PINS.items():
        f=source/name
        if f.is_symlink() or not f.is_file() or f.stat().st_size>limit:
            raise ValueError("invalid pinned input: "+name)
        with f.open("rb") as stream:
            data=stream.read(limit+1)
        if len(data)>limit or sha(data)!=expected:
            raise ValueError("pin mismatch: "+name)
        inputs[name]=data
    if len(inputs["public.md"])!=3077:
        raise ValueError("unexpected public receipt size")
    os.umask(0o077)
    destination.mkdir(mode=0o700, exist_ok=False)
    for name in ("server_readonly_guarded.py","requirements.lock"):
        with (destination/name).open("xb") as f: f.write(inputs[name])
    db=destination/"artifacts.sqlite3"
    with sqlite3.connect(db) as c:
        c.execute("CREATE TABLE artifacts(name TEXT PRIMARY KEY,digest TEXT NOT NULL,payload BLOB NOT NULL)")
        c.execute("INSERT INTO artifacts VALUES (?,?,?)",(NAME,PINS["public.md"][0],inputs["public.md"]))
    db.chmod(0o400)
    with sqlite3.connect(db.resolve().as_uri()+"?mode=ro",uri=True) as c:
        assert c.execute("PRAGMA integrity_check").fetchone()==("ok",)
        assert c.execute("SELECT count(*) FROM artifacts").fetchone()==(1,)
    manifest={"schema":"northstar-reviewed-public-only-v1","inputs":{n:{"sha256":sha(d),"bytes":len(d)} for n,d in inputs.items()},"db_sha256":sha(db.read_bytes()),"database_rows":1,"remote_start_authorized":False}
    with (destination/"manifest.json").open("x") as f: json.dump(manifest,f,sort_keys=True)
    return manifest

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path)
    p.add_argument("destination",type=Path)
    a=p.parse_args()
    print(json.dumps(prepare(a.source,a.destination),sort_keys=True))
