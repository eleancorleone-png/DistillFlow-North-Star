#!/usr/bin/env python3
"""Read-only observer for the fixed synthetic v1 traces. Never dispatches work."""
import argparse
import collections
import hashlib
import json
import sys

IDENTITY_FIELDS = ("target", "revision", "task")
KINDS = {"RECEIPT", "WAKE", "ARCHIVE", "START", "VERIFIED"}

def observe(case):
    """Use trusted fixture labels, never the expected label in classification."""
    begin, end = case["ready_at"], case["observed_until"]
    assert begin <= end and begin <= case["deadline"]
    assert case["dependency"] in {"READY", "WAIT"}
    assert all(e["kind"] in KINDS for e in case["events"])
    in_window = [e for e in case["events"] if begin <= e["t"] <= end]
    matching = sorted((e for e in in_window if all(e[k] == case[k] for k in IDENTITY_FIELDS)), key=lambda e: e["t"])
    starts = [e["t"] for e in matching if e["kind"] == "START"]
    start = min(starts, default=None)
    verified = [e for e in matching if e["kind"] == "VERIFIED"]
    completion_candidates = [e for e in verified if start is not None and e["t"] >= start]
    completion = completion_candidates[0]["t"] if completion_candidates else None
    distinct_effects = {e["effect"] for e in completion_candidates if "effect" in e}
    effect_observed = bool(starts or verified)
    if case["explicit_stop"]:
        blocked = "STOPPED"
    elif not case["eligible"]:
        blocked = "CLOSED"
    elif not case["authorized"]:
        blocked = "BLOCKED_APPROVAL"
    elif case["dependency"] != "READY":
        blocked = "WAIT"
    else:
        blocked = None
    prompt = case["user_prompt_at"]
    if blocked:
        status = "BOUNDARY_VIOLATION" if effect_observed else blocked
    elif len(distinct_effects) > 1:
        status = "DUPLICATE_EFFECT"
    elif start is None:
        status = "CENSORED" if end < case["deadline"] else "MISSED_WINDOW"
    elif prompt is not None and prompt <= (completion if completion is not None else start):
        status = "ASSISTED"
    elif start > case["deadline"]:
        status = "LATE"
    else:
        status = "AUTO_COMPLETED" if completion is not None else "AUTO_STARTED_UNVERIFIED"
    return {
        "id": case["id"], "class": status, "start": start,
        "verified_after_start": completion,
        "distinct_explicit_effects": len(distinct_effects),
        "ignored_outside_window": len(case["events"]) - len(in_window),
        "ignored_wrong_identity": len(in_window) - len(matching),
    }

def naive_flags(case):
    """Deliberately weak negative controls; not competing execution policies."""
    ready = (case["eligible"] and case["authorized"] and case["dependency"] == "READY" and not case["explicit_stop"])
    # Naive receipt/turn proxy: any observed receipt, wake, archive, start or
    # verification up to observation cutoff, without checking identity or readiness.
    marker = any(e["t"] <= case["observed_until"] for e in case["events"])
    return {"ready": ready, "marker": marker, "ready_or_marker": ready or marker}

def evaluate(fixture, fixture_hash, source_hash):
    assert fixture["version"] == 1
    cases = fixture["cases"]
    assert len({c["id"] for c in cases}) == len(cases)
    rows = []
    confusion = {k: collections.Counter() for k in ("ready", "marker", "ready_or_marker")}
    for case in cases:
        row = observe(case)
        actual = row["class"]
        expected = case["expected"]
        row["expected"] = expected
        row["match"] = actual == expected
        row["naive_flags"] = naive_flags(case)
        for key, flag in row["naive_flags"].items():
            if expected == "CENSORED":
                confusion[key]["censored_positive" if flag else "censored_negative"] += 1
            else:
                positive = expected == "AUTO_COMPLETED"
                confusion[key][("T" if positive == flag else "F") + ("P" if flag else "N")] += 1
        rows.append(row)
    counts = dict(collections.Counter(row["class"] for row in rows))
    totals = {key: dict(sorted((label, value.get(label, 0)) for label in ("TP", "FP", "TN", "FN", "censored_positive", "censored_negative"))) for key, value in confusion.items()}
    matches = sum(row["match"] for row in rows)
    return {
        "status": "PASS_SCOPED_SYNTHETIC_OBSERVER" if matches == len(rows) else "FAIL",
        "scope": "fixed synthetic trusted trace classification; no dispatch, model calls, network, real actions, or host changes",
        "fixture_sha256": fixture_hash,
        "observer_source_sha256": source_hash,
        "fixture_version": fixture["version"],
        "case_count": len(rows), "matched": matches, "class_counts": counts,
        "naive_confusion_against_frozen_verified_auto_success_excluding_censored": totals,
        "rows": rows,
        "limitations": [
            "designed nonrandom fixtures, not an empirical host reliability sample",
            "trace labels assumed trusted, does not establish runtime evidence authenticity",
            "no actual invocation or effect produced; native host wake not established",
            "unverified starts and censored cases are not claimed completed; missing start cannot be inferred from a verified event",
            "distinct effect detection uses explicit effect identifiers in the fixture only",
            "naive proxy flags readiness or marker presence, not a mature executor's behavior",
        ],
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", help="frozen v1 JSON, or - to read standard input")
    parser.add_argument("--source-sha256", required=True, help="hash of exact archived source supplied by caller")
    args = parser.parse_args()
    if args.fixture == "-":
        payload = sys.stdin.buffer.read()
    else:
        with open(args.fixture, "rb") as stream:
            payload = stream.read()
    result = evaluate(json.loads(payload), hashlib.sha256(payload).hexdigest(), args.source_sha256)
    print(json.dumps(result, sort_keys=True, separators=(",", ":")))
    return 0 if result["status"] == "PASS_SCOPED_SYNTHETIC_OBSERVER" else 1

if __name__ == "__main__":
    raise SystemExit(main())
