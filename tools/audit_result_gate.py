"""Classify official OSV-Scanner results for the fixed reviewed public lock.
No network calls or execution. Exit status is evidence, not merely JSON.
"""
import hashlib
import json
import re
from pathlib import Path

LOCK_SHA256 = "0d4d137f09c04505a82032ae28efe89a10f721e5acde7d4700db280c15350a4a"

def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()

def gate(exit_code: int, result: bytes, lock: bytes, stderr: bytes = b"") -> dict:
    digest=hashlib.sha256(result).hexdigest()
    def answer(status, **kw):
        return {"status":status,"exit_code":exit_code,"result_sha256":digest,**kw}
    if hashlib.sha256(lock).hexdigest()!=LOCK_SHA256:
        return answer("HOLD_LOCK_MISMATCH")
    if type(exit_code) is not int or exit_code not in (0,1) or stderr:
        return answer("HOLD_EXECUTION_OR_DIAGNOSTIC")
    try:
        expected={(normalize(n),v) for n,v in re.findall(r"^([A-Za-z0-9_.-]+)==([^\s\\]+)",lock.decode(),re.M)}
        d=json.loads(result)
        rows=[x for r in d["results"] for x in r["packages"]]
        actual={(normalize(x["package"]["name"]),x["package"]["version"]) for x in rows if x["package"]["ecosystem"]=="PyPI"}
        if len(expected)!=29 or len(rows)!=29 or actual!=expected:
            return answer("HOLD_INCOMPLETE_COVERAGE")
        findings=[v["id"] for row in rows for v in row.get("vulnerabilities",[])]
        if any(not isinstance(v,str) or not v for v in findings):
            return answer("HOLD_FINDING_FORMAT")
    except (ValueError,TypeError,KeyError,AttributeError):
        return answer("HOLD_RESULT_FORMAT")
    if exit_code==0 and not findings:
        return answer("NO_KNOWN_FINDINGS_REPORTED",packages=29,findings=[])
    if exit_code==1 and findings:
        return answer("KNOWN_FINDINGS_REPORTED",packages=29,findings=sorted(set(findings)))
    return answer("HOLD_EXIT_RESULT_CONFLICT")

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("exit_code",type=int)
    p.add_argument("lock",type=Path)
    p.add_argument("result",type=Path)
    p.add_argument("stderr",type=Path)
    a=p.parse_args()
    print(json.dumps(gate(a.exit_code,a.result.read_bytes(),a.lock.read_bytes(),a.stderr.read_bytes()),sort_keys=True))
