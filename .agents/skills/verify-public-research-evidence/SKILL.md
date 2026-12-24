---
name: verify-public-research-evidence
description: Recover and independently verify North Star or DF-FR public research artifacts, fixed commits, result digests, and scoped engineering claims. Use when a research seat hands off an actual receipt, candidate, or reproducible benchmark; not for accessing private data or unapproved experiments.
---

# Verify public research evidence

Use this when the task requires recovering or reviewing a fixed public result. Do not repeat experiments just to obtain a new receipt.

1. Start with the relevant real issue in [WORK-FEEDBACK](../../../WORK-FEEDBACK.md) if the task does not already identify the result. Obtain the exact public repository commit and file path. Read the receipt and only the source/manifest/result files needed for the claim. A Git commit ID is not a blob SHA; use the matching Git operation.
2. Bind evidence to actual source and conditions: exact versions, input manifest, case IDs and canonical order, result/checkpoint digests, exit codes, executed versus expected actions, and hardware/resource/host limits. Report missing evidence as unknown. If a result comes from a changed candidate, its source/manifest version must reflect the change; compare the actual numerical/ledger payload rather than forcing identical provenance.
3. For multi-part historical archives, first check the expected ordered parts, their sizes and outer digest. Decode/decompress only the intended archive; verify inner digest, allowlisted relative paths and each file hash before extraction into a new isolated directory. Never overwrite the original fixed files or execute recovered source merely to prove retrieval. An existing verified recovery program is preferable to a new parser.
4. Prefer deterministic readback, independent arithmetic/structural checks and explicit negative controls appropriate to the question. Do not conflate structural validation, matching digests, independently recomputed raw ledgers, matched performance measurements, and formal acceptance. For performance compare like-for-like hardware, workload, exact output, warm/cold conditions, resource bounds and instrumented versus uninstrumented timings. Preserve failed runs, host changes and negative findings.
5. Give the main seat a concise outcome (what actually ran/read, source/result references, exact success/failure and scope, next genuine unresolved issue). No new accounts/model calls, credentials, real financial data, paid services, permissions or publishing authority follows from this skill. If the task is already complete or its preconditions are missing, stop the affected path rather than manufacture work.
