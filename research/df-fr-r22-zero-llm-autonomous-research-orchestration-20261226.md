# DF-FR V0.9 R22 — Zero-LLM autonomous operation, durable orchestration and safety governance
2026-12-26 | External technical survey and fixed engineering-evidence review complete; implementation and acceptance HOLD.
Baseline: DistillFlow/vision/prd/DF-FR-PRD-V0.9-BINANCE-FIRST-DYNAMIC-BASELINE.md at commit 090674696e9fcf47f8613bd82bee1d286bab575d.
Prior research: R01–R21 and R26. Hard boundaries: read-only public market data only where permitted; virtual accounts only; no real orders, no credentials, no order endpoint or live execution adapter; no additional paid services/data/API; no model training on restricted Binance data or derived labels; strategy decisions >=1 minute; zero LLM in runtime. This is research/design, not a PRD amendment, deployment, or permission to connect external services.

## 1. Executive conclusion
DF-FR can plausibly run a substantial, bounded research-production loop with zero LLM calls at runtime, provided the research question and action space are already formalized. Programs can collect approved public data, validate data quality, update features, run frozen strategies and simulators, calculate metrics, apply predeclared risk and statistical gates, schedule the next permitted experiment, recover interrupted jobs, and produce evidence packages.

This is not the same as fully autonomous scientific discovery. Open-ended hypothesis invention, causal interpretation, novel mechanism explanation, and deciding whether a model's assumptions are economically meaningful remain outside a deterministic pipeline unless represented as explicit machine-checkable rules. The recommended architecture is therefore:
- deterministic runtime core: no LLM dependency;
- bounded research policy: finite approved experiment/action catalogue and budgets;
- durable event-driven orchestration: persist state and recover;
- separate policy/authorization gate: deny by default;
- evidence and provenance: immutable inputs, versions, outputs, failures and reviewer decisions;
- optional model/researcher advisory lane: invoked only for a genuine unresolved question, never as a runtime dependency or authority to bypass policy.

Do not adopt a large orchestration platform merely because it is mature. First map current FR execution into durable task boundaries; then run a small comparative spike. A local SQLite/append-only journal plus existing runner may be the lowest-cost initial option. Temporal or Restate are strongest candidates if multi-process recovery and long-running workflows become necessary. Prefect/Dagster fit data/asset pipelines and scheduled refresh; Airflow is heavier and batch-DAG oriented. Hatchet is a promising durable task/workflow alternative but requires maturity/operational audit.

## 2. External research and primary sources
### Durable execution and deterministic replay
- Temporal, Durable Execution https://docs.temporal.io/durable-execution explains persisted workflow progress, event history replay, activity retries and recovery after worker failures. Transient errors can be retried; permanent errors preserve state until intervention; negative domain outcomes are values, not automatically failures.
- Temporal Event History https://docs.temporal.io/encyclopedia/event-history describes an append-only event log as both recovery source and audit record. Workflow code is replayed to reconstruct state; already completed activities return recorded results rather than being repeated.
- Temporal workflow determinism https://docs.temporal.io/workflows and Python versioning https://docs.temporal.io/develop/python/workflows/versioning require workflow decisions to be deterministic on replay. Time, randomness, external API calls, database I/O and other nondeterministic work belong in Activities or recorded side-effect mechanisms. Workflow code changes require versioning/patching to keep old histories replayable.
- Temporal retry policy https://docs.temporal.io/encyclopedia/retry-policies and Python activity guidance https://docs.temporal.io/develop/python/activities/execution: Activities are at-least-once in practice and must be idempotent; a crash after an external side effect but before completion acknowledgement can cause retry. Use idempotency keys and read-after-write verification. Never claim global exactly-once execution merely because the workflow engine persists history.
- Temporal history limits https://docs.temporal.io/workflow-execution/event: event histories have size/count limits and long-running workflows may need Continue-As-New. Persist compact references to large artifacts, not raw market data blobs in workflow history.
- Restate workflows https://docs.restate.dev/tour/workflows and key concepts https://docs.restate.dev/foundations/key-concepts describe journaled durable steps, replay, virtual objects and idempotent service calls. A relevant alternative for durable services and event-driven functions.
- Hatchet docs https://docs.hatchet.run/v1/durable-execution and architecture guarantees https://docs.hatchet.run/v1/architecture-and-guarantees describe durable task logs, retry/replay, persisted state transitions, worker recovery and at-least-once execution. Tasks must be idempotent; “exactly-once” wording must not obscure side-effect duplication boundaries.
### Workflow and data orchestration
- Prefect V3 https://www.prefect.io/docs/v3/get-started positions Python functions as workflows, with state tracking, retries, monitoring and recovery. Better fit for flexible Python jobs and moderate data pipelines than a strict event-sourced workflow core.
- Dagster automation https://dagster.io/docs/guides/automate and sensors https://dagster.io/docs/guides/automate/sensors support schedules, declarative asset automation and event sensors. Strong fit when data products and their lineage/partitions are first-class.
- Apache Airflow scheduler https://airflow.apache.org/docs/apache-airflow/stable/scheduler.html and DAG model https://airflow.apache.org/docs/apache-airflow/2.5.2/core-concepts/overview.html: scheduler triggers DAG tasks when dependencies complete; well-established batch orchestration, but a persistent multi-component deployment may be unnecessary overhead for a personal, local-first lab.
- OpenLineage https://openlineage.io/docs/ is an open standard for job, run and dataset lineage events, with Marquez reference backend and integrations. Useful if current evidence metadata becomes fragmented across pipeline tools; do not introduce a separate lineage server before a concrete interoperability need.
- DVC pipeline and experiment versioning https://dvc.org/blog/jupyter-notebook-dvc-pipeline/ describes tracking code, parameters, data, models, metrics and plots through Git plus content-addressed storage. Use the underlying reproducibility principle, but avoid a new data platform if current CAR/GitHub manifests already meet the requirement.
### Policy and human approval
- Open Policy Agent (OPA) https://www.openpolicyagent.org/docs is a CNCF graduated general-purpose policy engine; it separates policy decision from enforcement and evaluates structured inputs using Rego.
- Cedar https://docs.cedarpolicy.com/ and implementation https://github.com/cedar-policy/cedar provide a purpose-built authorization language with RBAC/ABAC-style principals, actions, resources and context, separate policies and validation. Cedar is a permission engine, not a workflow scheduler.
- Use policy-as-code to enforce action-level boundaries: allow public unauthenticated market-data reads only; deny credentials, private account endpoints, order placement/cancel, transfers, leverage changes, paid services and deployment. The application must enforce decisions at the actual network/process boundary; policy text alone is not a sandbox.
### Event-driven architecture and reliability principles
- Event-driven architecture should use explicit event schemas, durable event journal, idempotent consumers, bounded retries, dead-letter/quarantine states, backpressure, and observable lag. The event log is authoritative; derived state is rebuildable.
- “Exactly once” across a database and arbitrary external side effect is generally not obtained by a queue option alone. Use transactional outbox/inbox or single-writer transactional state, deterministic task IDs, idempotency keys, unique constraints and reconciliation.
- Fault tolerance requires classifying failure: transient retry; permanent HOLD pending intervention; invalid input quarantine; negative scientific result as completed result; policy denial as terminal DENIED; cancellation as explicit state. Never retry every failure indiscriminately.
No benchmark, deployment or operational reliability test was run in this survey.

## 3. Zero-LLM runtime: what is and is not automatable
### Suitable for deterministic automation
1. Public-data collection under approved allowlist, schema and rate policy.
2. Sequence validation, gap detection, stale data quarantine and deterministic replay (R21).
3. Feature generation, regime detectors with frozen parameters, and drift monitoring (R08/R21).
4. Candidate strategy evaluation from a bounded approved grammar/catalogue (R12/R13).
5. Simulation, cost/funding/fee/slippage accounting and portfolio/risk calculations (R01–R20/R26).
6. Pre-registered statistical tests, multiplicity correction, walk-forward/lockbox management and stopping gates (R19).
7. Resource scheduling, checkpointing, resume, deduplication, evidence hashing, lineage and dashboards.
8. Triggering only pre-authorized experiment templates when explicit criteria are met.
### Not safely reducible to “program just decides”
- inventing new economic hypotheses outside the encoded grammar;
- explaining why a market “favours” a strategy as a causal claim;
- deciding a synthetic market is plausible based only on an aggregate similarity score;
- deciding whether a new data source or dependency is legally/contractually permitted;
- expanding the action space, risk budget or permission boundary;
- overriding failed/unknown acceptance because a result appears promising.
Those decisions require human or separately authorized independent research review. An LLM may draft candidate explanations, but they must be treated as hypotheses and tested, not as control instructions.

## 4. Proposed DF-FR control architecture
Layer A — Event journal / authoritative state:
- Append-only records: event_id, event_type, schema_version, event_time, received_time, source_id, task_id, run_id, parent_event_id, idempotency_key, payload_ref, code/config/data hashes, actor, policy decision and result.
- Store large raw data and ledgers as content-addressed files; event log holds immutable references, hashes and compact metadata.
- State is derived from journal and explicit state-transition rules. Every transition records previous state, new state, reason and actor.
Layer B — Deterministic state machine:
- RESEARCH_PROPOSED -> POLICY_CHECK -> APPROVED_BOUNDED -> DATA_READY -> INPUT_FROZEN -> QUEUED -> RUNNING -> VALIDATING -> ACCEPTED_SCOPED / REJECTED / INCONCLUSIVE / HOLD.
- Execution substate: PENDING, CLAIMED, RUNNING, CHECKPOINTED, RETRY_WAIT, SUCCEEDED, FAILED_TRANSIENT, FAILED_PERMANENT, QUARANTINED, CANCELLED.
- Scientific result states are not execution errors: NEGATIVE_RESULT, ZERO_WINNER, INCONCLUSIVE and UNKNOWN are valid terminal outcomes.
- State transitions are versioned; illegal transitions fail closed.
Layer C — Scheduler/orchestrator:
- Trigger by explicit events (new permitted data partition, completed upstream asset, threshold crossing, scheduled research window, owner approval).
- Enforce concurrency/resource quotas, per-symbol and per-strategy limits, global CPU/RAM/disk budget, cooldowns, priority and fairness.
- Use deterministic task key = hash(research_id, frozen_input_hash, code_version, config_version, seed, task_shard). Unique constraint prevents duplicate logical runs.
- Scheduler may select among already approved tasks; it cannot create new permission or enlarge budgets.
Layer D — Sandboxed workers:
- Workers execute pure computation or narrowly scoped read-only collection. No credentials; network egress deny-by-default except explicitly approved public market-data hosts/paths; no order endpoint DNS/route; no write access to policy/evidence roots.
- Runtime configuration freezes dependencies, code commit, input hashes, parameters, random seed and clock semantics.
- Long computations checkpoint at natural shard/case boundaries; atomic commit of one shard and output manifest.
Layer E — Policy engine / independent guard:
- Evaluate principal, action, resource, context and scope before task start and before any external I/O.
- Deny all account endpoints, private endpoints, trade/order/cancel, transfer, withdrawal, leverage, paid API, credential read, policy modification, deployment and PRD mutation by default.
- Policy changes require Owner approval, immutable version, tests and independent review. The worker cannot modify its own policy.
- Hard guard at network allowlist/firewall plus API wrapper and test harness. A compromised workflow definition must not be able to route around it.
Layer F — Evidence/provenance:
- Manifest binds task spec -> exact input bytes or legal fixed reference -> code/dependency/config -> execution attempt -> output bytes -> metrics -> reviewer decision.
- Use signed/append-only commit or immutable archive; hash is integrity aid, not proof of truth. Independent recomputation and trusted source-to-output binding are required (FR047).
- Preserve failed attempts, retry reasons, policy denials, cancellations, and negative results.
Layer G — Human/research review:
- Owner approves policy/budget changes, new data sources, new strategy classes, real-world integration, and any future trading permission (not part of current PRD).
- Independent reviewer checks scientific claims, leakage, statistical correction and evidence integrity.
- LLM/advisory agent can be called on unresolved exceptions only, with read-only evidence bundle; it cannot mutate policy or run side effects.
Layer H — Observability/control console:
- Show state, queue, active worker, resource use, retry count, data freshness, evidence links, denied operations, HOLD reason and human approvals.
- Controls: pause, resume, cancel, quarantine, approve a scoped proposal. No “one-click trade” or credential controls.

## 5. Orchestrator selection — reuse first, avoid platform duplication
| Candidate | Strength | Fit to DF-FR | Caveat / decision |
| Temporal | Durable event history, deterministic replay, long-lived workflows, signals/timers, retries | Best candidate for complex cross-process orchestration and recoverable experiment lifecycles | Requires server/worker operations, versioning discipline, idempotent activities; may be excessive now |
| Restate | Journaled durable functions, replay, virtual objects, service-oriented event workflows | Strong compact alternative for durable event-driven services | Validate operational footprint, language/runtime fit and community maturity before choice |
| Hatchet | Durable task engine, retries, event triggers, concurrency and scheduling | Promising if task queue plus durable workflow is needed | At-least-once execution; audit deployment, API and migration costs |
| Prefect | Python-first orchestration, state/retries, deployments | Good for Python batch pipelines and scheduled experiments | Less compelling as sole authority for strict state/event-sourced safety |
| Dagster | Asset/data lineage, partitions, sensors, declarative automation | Good if market data and research outputs become asset graph | Asset-centric model may not cover all long-running workflow semantics |
| Airflow | Mature DAG scheduling and broad ecosystem | Batch ETL/backfill only if workload warrants | Heavier persistent stack; not first choice for event-rich local research runtime |
| OPA / Cedar | Explicit policy decision and separation from code | Add a policy layer if action/role/scope complexity warrants | Not orchestrators; a local typed allowlist may suffice for first slice |
| OpenLineage | Cross-tool lineage event schema | Adopt selectively for interoperability | Does not itself store all raw evidence or guarantee authenticity |
Decision: do not select a platform in R22. Prototype the same 3 failure/recovery scenarios against (a) current lightweight runner + SQLite journal and (b) one durable engine (Temporal or Restate). Compare correctness, recovery, resource footprint and operational burden. Use Prefect/Dagster only if asset/data orchestration is the actual bottleneck.

## 6. Reliability semantics and failure policy
- At-least-once worker execution is normal. Exactly-once logical result is approximated by idempotent task keys + transactional commit + immutable result binding + deduplication. External reads may repeat; they must be safe and rate-limited.
- Retry only transient classes: timeout, temporary network failure, rate-limit with Retry-After, worker loss. Exponential backoff with jitter and finite attempt/elapsed budget. No hot-loop retries.
- Permanent errors: schema mismatch, invalid instrument, unknown data license, deterministic code bug, checksum mismatch, policy deny -> HOLD/QUARANTINED pending intervention.
- Negative science: strategy fails risk gate, no winner, drift detected, simulator mismatch -> record result; do not retry merely to get a better result.
- Partial work: commit natural shards atomically; on restart verify prior shard output against frozen manifest, compute only missing shards; reject duplicate IDs and mismatched input hashes.
- External side effects: current scope only read-only public data; if future write side effects are ever separately authorized, require idempotency keys, outbox/inbox, read-after-write reconciliation and human approval. Not enabled in this design.
- Backpressure: bounded queue, per-host rate limits, concurrency cap, worker slots, circuit breaker and stale-data pause.
- Cancellation and shutdown: graceful checkpoint, mark CANCELLED/PAUSED, never mark incomplete run as success.
- Workflow versioning: new code version starts new run or explicitly versioned continuation; never replay old history with silently changed semantics.
- Clock/randomness: event-time and receive-time are distinct; workflow timers and seeds are recorded. No direct wall-clock/random API in deterministic orchestration decisions unless result is persisted.
- Disaster recovery: backups of journal, manifests, policy versions and content-addressed artifacts; periodic restore drill; GitHub archive is evidence copy, not sole runtime database.

## 7. R01–R21 integration map
- R01–R04/R26: market data, fees, funding, slippage and execution contracts become deterministic worker tasks with frozen rule versions.
- R05–R07: synthetic market generation and fast parallel simulation become bounded shards with reproducible seeds and resource caps.
- R08–R10: regime detection and strategy selection become frozen, testable policies; no autonomous strategy switching outside validated policy.
- R11–R13: coevolution, GP and QD operate within bounded candidate grammars and trial budgets; behavioral fingerprints and full trial ledger retained.
- R14–R16: capacity, portfolio risk and surrogate models are tasks with uncertainty/fidelity gates; surrogate cannot promote a strategy by itself.
- R17: active learning can prioritize approved experiments but cannot suppress mandatory stress/control/holdout runs or expand budgets.
- R18: causal claims require pre-registered interventions and explicit causal graph; orchestration cannot turn simulation association into real-market causality.
- R19: all trial attempts, lockbox access, sequential/multiple-testing correction and purged time split are enforced as workflow invariants.
- R20: mandatory stress scenarios receive reserved compute and cannot be optimized away.
- R21: read-only capture, sequence validation, quarantine, deterministic replay and shadow evaluation are isolated workers. No order routes.
- R26: fee policy version is frozen with each experiment; policy changes create new versioned runs.
## 8. Existing engineering evidence reread
- PRD V0.9 fixed baseline at https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/vision/prd/DF-FR-PRD-V0.9-BINANCE-FIRST-DYNAMIC-BASELINE.md explicitly prohibits live trading, account operation, leverage and additional paid data/API; mandates virtual research, data rights, deterministic evidence and Owner console. R22 cannot expand these.
- FR040 receipt https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-040-receipt.json: 1,000 synthetic cases / 100M valid events / 80.226s / peak RSS 3,551,356 KiB; cgroup limits UNKNOWN; real_data=false; rank NOT_RUN. One bounded fast-screen observation, not a continuous autonomous system or proven capacity.
- FR044 receipt https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-044-receipt.json: 8 synthetic cases, 4,096 events; interrupted after 3 committed, restarted process computed five missing, second resume zero, exact output equality. Scope excludes power-loss, multiwriter, cross-host, mid-case and 100M-event recovery. This is the best concrete recovery primitive to extend by natural shards.
- FR047 receipt https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-047-receipt.json: structurally self-consistent swapped payload with equal aggregate totals was accepted by a verifier despite mismatch with trusted ledger. R22 must not treat a task's own digest as trusted proof; bind input/task/worker/output to independent source-of-truth manifest.
- FR015 receipt https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-015-receipt.json: bounded typed GP lineage succeeded but only two behavior fingerprints; orchestration must retain behavior-level diversity and negative results, not count task/candidate volume.
- R21 https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/b54604828174a815cc73494ef75348b882b7a042/research/df-fr-r21-readonly-shadow-feedback-sim-to-real-calibration-20261226.md: proposed read-only market journal, deterministic replay, frozen shadow strategy, UNKNOWN execution fills and drift quarantine; R22 makes these durable scheduled tasks with policy boundaries.
No new code, package install, live data capture, external service deployment, market request, experiment run, or PRD edit was performed. This is a literature survey and fixed-evidence design review.

## 9. Proposed engineering experiments (not executed)
E01 deterministic workflow replay: same frozen workflow input/event history on two fresh workers yields identical decisions and command sequence; deliberately change code/version and require compatibility guard.
E02 crash recovery: terminate worker at before-start, mid-task, after computation-before-commit, after commit-before-ack; verify no missing or duplicate logical output and exact resume.
E03 idempotency and transactional commit: duplicate delivery, concurrent duplicate task key, timeout after commit; verify unique result and no double-counted metrics.
E04 failure taxonomy: transient timeout, 429/Retry-After, permanent schema error, policy deny, negative scientific result, invalid source, cancellation; assert each maps to correct state and retry/no-retry behavior.
E05 state-machine property tests: generate legal/illegal transitions; reject illegal transitions; preserve terminal negative/HOLD outcomes; verify every state transition has actor/reason/version.
E06 resource governor: CPU/RAM/disk/worker quotas, queue backpressure, per-host rate limit, cooldown and starvation tests; ensure mandatory controls/stress jobs retain reserved budget.
E07 policy boundary: network allowlist tests prove only approved public market-data hosts/paths; attempt private account, credential, order/cancel, transfer, paid API, policy mutation and deployment actions; all denied at process/network layer and audited.
E08 evidence lineage attack: substitute input, swap task IDs, recompute outer digest, alter worker version, duplicate artifact, truncate event log; independent verifier rejects and identifies first broken binding.
E09 interruption and backup restore: restore journal/manifests/artifacts from backup, verify hashes and task states, continue missing shards only.
E10 end-to-end zero-LLM loop: frozen input -> quality gate -> simulation -> risk/statistical tests -> policy decision -> evidence package -> next preapproved task; instrument model endpoint and assert zero LLM calls.
E11 comparative orchestration spike: current SQLite runner vs Temporal or Restate for same scenarios; compare recovery correctness, latency, CPU/RAM/disk, operational complexity, event retention and versioning.
E12 human approval/governance: new data source, new candidate grammar, budget change, policy change and any future write-capability proposal all pause and require explicit Owner approval plus independent review.
Acceptance: 100% no unauthorized network route; 100% duplicate logical task deduplication; byte-identical output for deterministic fixtures; no lost committed shards; retry limits observed; negative scientific results preserved; zero LLM calls in runtime trace; complete provenance for every result; resource limits never exceeded; policy denials are auditable. Thresholds must be frozen before execution.

## 10. Adoption sequence and stop conditions
P0 — do not add a workflow platform yet. Specify event schema, task identity, state machine, failure taxonomy, idempotent shard commit and policy matrix using current project stack.
P1 — extend the proven FR044 natural-case recovery model to one real bounded research task and add FR047 trusted binding controls. Keep local/isolated and zero-cost.
P2 — build a no-LLM vertical slice: one frozen market-data fixture or existing synthetic fixture -> deterministic task -> risk metrics -> acceptance/negative result -> archive. No network needed.
P3 — only if cross-process orchestration or long waits create measured pain, compare Temporal and Restate; Prefect/Dagster for data asset pipelines, Hatchet as alternate, Airflow only for batch scale. Record deployment and resource cost.
P4 — add policy-as-code only when the permission matrix outgrows a small typed allowlist; enforcement must remain deny-by-default and outside worker control.
Stop/HOLD if: PRD boundary unclear; source permission unclear; event history cannot be restored; duplicate task may double count; evidence lineage fails; resource cap is exceeded; policy bypass is possible; data freshness invalid; lockbox leakage; negative results are overwritten; or proposed automation expands permissions/budget.
R22 conclusion: zero-LLM operation is feasible for the deterministic execution and evaluation envelope already specified by DF-FR. It does not eliminate the need for human governance or expert hypothesis generation. The strongest immediate move is to formalize and test the existing lightweight runner's state machine, task IDs, atomic commits and trusted lineage before adopting Temporal or another platform. R22 does not authorize any live trading or write access.
Research progress: R22 of 26 complete (R01–R22 and R26 archived; R23–R25 remain). Recommended R23: scientific knowledge assets, memory/provenance, failure reuse and cross-project evidence portability.
