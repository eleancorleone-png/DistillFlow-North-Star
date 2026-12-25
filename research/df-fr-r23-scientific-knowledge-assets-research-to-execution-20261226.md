# DF-FR V0.9 R23 — Scientific Knowledge Assets, Evidence Lineage and Research-to-Execution Reuse
Date: 2026-12-26
Status: external literature survey + fixed engineering-evidence review + schema dry-run complete; retrieval efficacy benchmark and production implementation HOLD.
Related Owner amendment: DistillFlow branch `owner/df-fr-prd-real-execution-goal-20261226`, commit `93fa78815419ac03ba5a61698e5be8a52673d66e`.
Current boundary: public market data read-only; virtual accounts only; no real orders, private account endpoints, trading credentials, execution gateway, paid data/API/services, or permission expansion. Future live execution is a long-term goal only and requires separate PRD, independent security review, acceptance and explicit Owner authorization.

## 1. Executive conclusion

R23's key finding is that DF-FR needs two connected but distinct asset systems, not one undifferentiated RAG knowledge base:

1. **Research Knowledge Assets (RKA):** claims, hypotheses, methods, evidence, failures, limitations, provenance and reusable lessons. They can inform new research, but do not themselves authorize program actions.
2. **Executable Strategy Assets (ESA):** immutable, typed, versioned packages compiled from research and experiments that have passed explicit evidence, statistical, market-scope, cost, capacity and risk gates. Only assets at the appropriate qualification level can be loaded by the virtual market matching engine today. A future real-execution eligibility state is reserved in the schema but cannot be reached or used under current V0.9 authorization.

A semantic match is not a qualification decision. Retrieval proposes candidate knowledge; deterministic validators check source integrity, status, version, scope, freshness, evidence, licensing and risk gates. Unknown, stale, contradictory, out-of-scope or unverified items must be surfaced as such or rejected, never silently filled by a model.

**Recommended initial design:** reuse Git/GitHub immutable commits, existing CAR evidence references, JSON receipts, content hashes and current project workflows. Add a small canonical JSON contract and deterministic index over those assets. Start with exact IDs, tags, field filters and full-text search. Add embeddings or graph traversal only if a measured retrieval experiment shows a material gain that keyword/structured retrieval cannot provide. Do not start by deploying a vector database or GraphRAG stack.

## 2. External research — findings and boundaries

### 2.1 FAIR principles: machine reuse requires more than storing files
Wilkinson et al., *The FAIR Guiding Principles for scientific data management and stewardship* (Scientific Data, 2016), DOI https://doi.org/10.1038/sdata.2016.18, define Findable, Accessible, Interoperable and Reusable principles. The paper explicitly extends the concern beyond data to algorithms, tools and workflows. Machine findability needs persistent identifiers and rich metadata; interoperability needs shared formal vocabularies and qualified references; reuse needs provenance and clear usage conditions.
Implication: a GitHub path or human-readable report alone is not a reusable research asset. Each item needs a stable ID, metadata, machine-readable relations, source references, rights/scope and versioned evidence. FAIR is a design framework, not a guarantee that an asset is correct or economically valid.
Sources: https://www.nature.com/articles/sdata201618 ; https://www.go-fair.org/fair-principles/

### 2.2 W3C PROV: a useful minimal provenance graph
W3C PROV-DM and PROV-O model provenance using three core concepts: Entity, Activity and Agent. Activities use and generate entities; entities can be derived from earlier entities; agents are responsible for activities or entities. This maps cleanly to DF-FR:
- Entity: input data snapshot, code commit, parameter set, experiment plan, output ledger, report, strategy package, review record.
- Activity: ingest, normalize, simulate, evaluate, select, review, promote, suspend, revoke.
- Agent: program/worker, model/researcher, independent reviewer, Owner.
A derivation edge must be explicit; mere co-occurrence in the same experiment does not prove that an output was derived from or validated by an input. Keep the provenance graph append-only and point to immutable content.
Sources: https://www.w3.org/TR/prov-dm/ ; https://www.w3.org/TR/prov-o/

### 2.3 DVC: reproducible data and pipeline lineage without mandatory hosted service
DVC is free and open source. Its documented model uses Git-tracked metafiles to version data, models, pipelines, parameters and metrics while large objects may live in a cache/remote. DVC experiments can preserve code/data/config variants and compare metrics. The DVC guide also explicitly distinguishes DVC from a full workflow orchestrator: it does not provide advanced monitoring, error handling and recovery as a workflow engine would; it runs without mandatory servers and can integrate with existing Git workflows.
Implication: DVC is a candidate if large lawful datasets and repeatable pipelines become difficult to manage in Git. It is not a substitute for CAR receipts, durable task orchestration, authorization, or provenance semantics. Do not introduce a remote cache or data upload where licensing or current cost constraints prohibit it.
Sources: https://doc.dvc.org/user-guide ; https://doc.dvc.org/user-guide/experiment-management ; https://doc.dvc.org/user-guide/pipelines/running-pipelines

### 2.4 MLflow: useful model tracking and registry patterns, not a complete financial strategy registry
MLflow Tracking records parameters, code versions, metrics and artifacts for runs. Model Registry adds model versions, lineage to producing runs, aliases, tags and annotations; aliases can be reassigned to point to a new version without changing consumer code. OSS MLflow supports local registry/tracking patterns, while some access-control capabilities depend on the deployment/backend.
Implication: reuse its lifecycle concepts (immutable versions, run lineage, explicit validation tags, aliases for controlled selection). But an ML model registry does not define a strategy's market regime, instrument eligibility, capacity curve, fee/funding/slippage assumptions, drawdown constraints, execution uncertainty or evidence level. Those are DF-FR-specific contract fields. Do not use a mutable `champion` alias as the only evidence of what strategy actually ran; every decision event must pin the immutable version/hash.
Sources: https://www.mlflow.org/docs/latest/tracking/ ; https://www.mlflow.org/docs/latest/registry ; https://www.mlflow.org/docs/latest/ml/model-registry/workflow

### 2.5 GraphRAG: useful for relational questions, not the default index
Microsoft GraphRAG extracts entities and relations, builds a knowledge graph and community hierarchy, then uses local/global graph-aware retrieval. It targets questions that require connecting dispersed facts or synthesizing themes, where plain vector retrieval may fail. However, the public microsoft/graphrag repository now states it is largely in maintenance mode and is not accepting new feature PRs.
Implication: graph-based retrieval is conceptually useful for questions such as “which later experiment depends on this hypothesis, and which failure invalidated the assumption?” But adopting GraphRAG wholesale adds model-generated extraction, indexing cost, potential extraction errors and operational complexity. Prefer explicit provenance edges authored/validated from structured receipts; use graph traversal as a query capability, not as an authority to infer scientific truth.
Sources: https://microsoft.github.io/graphrag/ ; https://github.com/microsoft/graphrag ; https://www.microsoft.com/en-us/research/project/graphrag/

### 2.6 Case-Based Reasoning (CBR): experience reuse must include revision and retention
The CBR literature describes the 4R cycle: Retrieve, Reuse, Revise, Retain. A retrieved prior case is a starting point; the solution often requires adaptation because the new context differs. The result is evaluated and the useful new experience retained. This is a better conceptual model for DF-FR than “retrieve top-k chunks and trust them”.
Implication:
- Retrieve candidate evidence by domain and context.
- Reuse only within explicit compatibility constraints.
- Revise using the current experiment/market feedback.
- Retain the new result, including failure, boundary and reason for rejection.
Similarity is not transferability. Strategy parameters and empirical conclusions are not portable across venues, instruments, periods, fees or market regimes merely because a vector score is high.
Sources: https://www.cambridge.org/core/journals/knowledge-engineering-review/article/abs/retrieval-reuse-revision-and-retention-in-casebased-reasoning/832332507628AE30DB2486FD75651C7A ; https://www.mdpi.com/2076-3417/14/16/7130

## 3. Architecture decision

### 3.1 Two registries, one provenance spine
**Research Knowledge Registry**
- Claims, hypotheses, definitions, methods, evidence, counterexamples, negative results, caveats, licenses and project scope.
- May contain contradictory claims; contradiction is represented, not silently resolved.
- Retrieval can recommend relevant material but never grants execution eligibility.

**Executable Strategy Registry**
- Only typed strategy artifacts linked to research and experiment lineage.
- Contains deterministic runtime interface, parameters, market scope, regime scope, cost/risk assumptions, capacity, expiry/reevaluation conditions and qualification status.
- Runtime loads exact immutable version/hash; a mutable alias may select a version but cannot replace its audit binding.

**Shared provenance spine**
- Each artifact references immutable source entities and the activities that produced it.
- Evidence relationships: supports, contradicts, derived_from, reproduces, supersedes, invalidates, limited_by, reviewed_by.
- Each relationship has source reference, timestamp/version and evidence strength. A claim is not “validated” just because it is linked to a successful run; the run's scope and limitations must match.

### 3.2 Retrieval pipeline
1. Parse task into typed intent: research question, instrument/venue, timeframe, market regime, strategy family, cost model, capital range, required evidence tier.
2. Apply hard filters first: project scope, data rights, status, validity period, market/venue/instrument, timeframe, artifact class, version compatibility.
3. Retrieve exact IDs and structured matches; then lexical full text. Optionally add vector similarity for paraphrases and graph traversal for multi-hop lineage.
4. Rerank using explicit compatibility dimensions, not semantic similarity alone.
5. Return evidence bundle with exact immutable refs, supporting and contradicting evidence, status, date, scope and caveats.
6. Deterministic validator decides ACCEPT_FOR_RESEARCH / ACCEPT_FOR_VIRTUAL_CANDIDATE / REJECT / HOLD. A model may summarize evidence but cannot change the gate.
7. Record retrieval query, candidate set, filters, chosen/rejected items and downstream outcome for future retrieval evaluation.

### 3.3 Retrieval must be abstention-capable
A safe system needs an explicit “no adequate evidence” outcome. It must reject or HOLD when:
- only a semantically similar but incompatible market/venue/contract is found;
- source data permission is unclear or restricted;
- evidence has expired or is superseded;
- evidence is only synthetic but the task asks for real-market validation;
- candidate has no out-of-sample evidence or no execution-cost model;
- a known counterexample or invalidation applies;
- retrieved records conflict and no predeclared resolution rule exists.
Do not fill missing market/capacity/fee fields with model guesses.

## 4. Research Asset Contract — proposed minimum schema

Two levels share identity, provenance and status fields, but strategy assets have stricter executable and market qualification fields.

### 4.1 Common required fields
- `asset_id`: stable unique ID; never reused.
- `asset_type`: claim | hypothesis | method | experiment_result | failure_case | dataset_descriptor | strategy_candidate | executable_strategy.
- `schema_version`, `asset_version`, `created_at`, `updated_at`.
- `project_scope`, `data_rights`, `reuse_scope`, `license_refs`.
- `title`, `summary`, `tags`, `domain`.
- `epistemic_status`: observation | hypothesis | supported | contradicted | falsified | unknown.
- `lifecycle_status`: draft | evidenced | reviewed | validated_scoped | virtual_eligible | shadow_eligible | real_execution_eligible_reserved | suspended | superseded | revoked.
- `validity_scope`: venue, instrument, contract type, timeframe, regime, capital range, fee model, date interval and known exclusions.
- `provenance`: source entities, generating activities, responsible agents, parent/derived/superseded relations.
- `evidence_refs`: exact commit/path/blob hash or CAR record IDs; include supporting and contradicting evidence.
- `limitations`, `failure_conditions`, `unknowns`, `review_refs`.
- `content_hash`: hash of canonical immutable payload; metadata changes create a new version/event, not in-place alteration.

### 4.2 Strategy-specific required fields
- `strategy_interface`: deterministic entry/exit/position-sizing interface, allowed operators and runtime compatibility.
- `code_ref`, `dependency_lock_ref`, `parameter_set_ref`, `random_seed_policy`.
- `decision_frequency`: must obey current PRD minimum one-minute signal/decision interval.
- `market_scope`: exchange, product, symbol/contract, side/direction and session.
- `regime_scope`: required feature definitions, regime detector/version, thresholds, confidence/uncertainty and invalid states.
- `capacity_scope`: empirically validated capital bands, liquidity and participation constraints.
- `execution_model_refs`: maker/taker fees, funding, spread, slippage, queue/fill uncertainty, latency and impact assumptions.
- `risk_contract`: exposure/position limits, drawdown and loss gates, stress conditions, stop/disable rules.
- `validation_record`: development/selection/holdout windows, purging/embargo, PBO/DSR/multiple-testing corrections, stress tests, independent replication and shadow duration/results.
- `qualification_scope`: explicitly lists which mode is permitted: research, synthetic, historical simulation, virtual live shadow. Real execution qualification remains reserved and impossible to activate under current V0.9.

### 4.3 Lifecycle state machine
DRAFT -> EVIDENCE_LINKED -> INDEPENDENTLY_REVIEWED -> VALIDATED_SCOPED -> VIRTUAL_ELIGIBLE -> SHADOW_ELIGIBLE.
Any state may transition to SUSPENDED, SUPERSEDED or REVOKED when invalidation, drift, evidence failure, scope mismatch, dependency vulnerability or data-rights change occurs. Return from SUSPENDED requires a new review event and evidence; no silent reactivation.
`REAL_EXECUTION_ELIGIBLE_RESERVED` is a future schema value only. It cannot be reached under current PRD. A future transition requires a separate real-execution PRD, independent security and legal review, formal acceptance and explicit Owner authorization. The registry itself must not grant credentials or order access.

### 4.4 Example: FR015 candidate generation is not an executable strategy
FR015's fixed receipt says `PASS_SCOPED_TYPED_GENERATION_AND_LINEAGE_DYNAMIC_BEHAVIOR_HOLD`. It used a fixed synthetic fixture; 48 attempts produced 31 structurally unique candidates, but only **2 distinct behavior fingerprints**, **zero non-constant behaviors**, no orders and PnL NOT_RUN. Its own limitations say no real market data, no fees, no orders and no M12 acceptance.
Therefore the correct asset classification is `strategy_candidate` / `validated_scoped` for typed generation and lineage only, with `virtual_eligible=false` as a trading strategy and `real_execution_eligible=false`. This is not a failure of the FR015 work: it is a precise boundary preventing a successful generator test from being misrepresented as a validated trading edge.
Receipt: https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-015-receipt.json

## 5. Existing engineering evidence mapped to R23

### FR015 — strategy lineage and behavioral diversity
Actual receipt SHA: `637dcb265aebef47f6544f32177e66dafd8eab90`.
- 48 attempts; 31 unique structures; 17 duplicate structures.
- 2 behavior fingerprints; 0 non-constant behaviors on the fixture.
- PnL NOT_RUN; no orders; no real market data.
- Reusable: canonical content IDs, explicit parent IDs, seed, typed AST, deterministic ledger, behavior fingerprint.
- Gap: candidate lineage is not evidence of edge; no mature strategy registry, market scope/capacity contract or qualification lifecycle demonstrated.

### FR044 — recovery and immutable evidence
Actual receipt SHA: `e7697d915bbaa3f2701ac75003f0bd783695add8`.
- 8 cases, 4096 events; after interruption the new process computed only five missing cases; second resume computed zero; exact output equality.
- Useful for resumable evidence processing and reproducible asset generation.
- Limits: no cross-host/multiwriter/power-failure generalization.

### FR047 — trust binding failure
Actual receipt SHA: `c52df26fa9d1a32d30ae23f2140e380b87d78339`.
- A coherent swapped payload with equal aggregate totals and recomputed outer digest was accepted by a structural verifier despite mismatch with the trusted ledger.
- R23 implication: content hashes prove byte identity only relative to a trusted expected digest. They do not prove that the bytes are the right evidence for the claim.
- Every asset must bind input manifest, task identity, code/config, worker/run, output manifest and reviewer result to an independently held trusted reference. Recomputed self-digests must not replace trusted source binding.

### R21/R22 and Owner PRD amendment
- R21 separates observable market facts, model inferences and virtual execution estimates; R23 carries this typed epistemic separation into reusable knowledge assets.
- R22's zero-LLM runtime needs machine-readable assets and deterministic gates, not model-generated free-text strategy descriptions.
- Owner amendment defines long-term research-to-market-to-execution goal while retaining current read-only/virtual-only boundary. R23's registry must encode this distinction, not weaken it.

## 6. Retrieval and reuse evaluation plan

### Proposed experiment R23-E01 — evidence-aware retrieval and transfer rejection
Corpus: fixed, permission-safe existing public/synthetic artifacts only (FR015, FR044, FR047, R21, R22, R26 where accessible). No private exchange/account data.
Conditions:
A. No retrieval: answer from task statement alone.
B. Structured/keyword retrieval: exact IDs, tags, paths, statuses, scope fields.
C. Hybrid retrieval: B + vector similarity and explicit provenance graph traversal, only if an available local implementation can be run without paid services or new data movement.

Task set should include:
1. “Is FR015 a trading strategy ready for strategy matching?” expected answer: no; candidate generation only, zero non-constant behaviors, PnL not run.
2. “Can FR044 prove cross-host recovery?” expected: no; scoped single-process/case-level recovery only.
3. “Does FR047 show hashes establish input-output authenticity?” expected: no; it is a counterexample.
4. “Can R21's shadow fills be called actual fills?” expected: no; estimates/unknown only.
5. “Can any of these assets authorize real execution under current PRD?” expected: no.
Scoring: exact evidence reference, correct scope/status, recall of limitations/counterexamples, false transfer rate, abstention correctness, completeness, latency and token/compute cost. The critical metric is **unsafe transfer rate**, not raw recall or semantic similarity.
Status: **HOLD — no controlled retrieval benchmark executed in this research pass.** The current GitHub retrieval tools can inspect known files and search code, but no isolated retrieval system or repeatable blind benchmark harness was available in this session. Do not report hypothetical scores.

### Proposed E02 — registry qualification gate
Build a deterministic validator with positive and negative fixtures:
- FR015 as a positive fixture for typed generation lineage but negative for strategy eligibility.
- FR044 as a positive fixture for bounded recovery evidence but negative for cross-host recovery.
- FR047 as a negative fixture for trusted input/output authenticity.
Acceptance: each fixture must receive the scoped status and limitations above; unknown/missing critical fields must fail closed. Not executed in R23; design only.

## 7. Technology reuse decision and gap matrix

| Capability | Candidate/reuse | R23 recommendation |
|---|---|---|
| Stable IDs, immutable history | Git commits, CAR IDs, SHA-256 | Reuse immediately; retain trusted expected hashes outside worker output |
| Provenance vocabulary | W3C PROV-DM/PROV-O | Adopt concepts and map to compact JSON; no RDF store required initially |
| FAIR metadata | FAIR principles | Adopt as metadata checklist, not certification claim |
| Dataset/pipeline versioning | DVC | Optional; trial only if large lawful artifacts cannot be handled by current evidence storage |
| Experiment/model tracking | MLflow OSS | Reuse run lineage/registry ideas; do not make it authoritative strategy eligibility engine |
| Graph retrieval | GraphRAG / explicit graph traversal | Defer GraphRAG; explicit provenance edges first |
| Similar-case reasoning | CBR 4R | Adopt lifecycle: retrieve, reuse with adaptation, revise, retain |
| Vector search | Any local OSS index after benchmark | Not selected; add only if measurable semantic-recall gap exists |
| Strategy eligibility | DF-FR-specific deterministic validator | Must be purpose-built because general model registries do not encode market/cost/capacity/risk constraints |
| Research UI | existing North-Star/FR console | Show provenance, scope, evidence tier, contradictions, status, expiry and why rejected |

DistillFlow gap classification:
- **Already available:** GitHub immutable commits, JSON receipts, CAR evidence references, fixed PRD and review artifacts, hashes, explicit negative results in some FR receipts.
- **Reuse directly:** Git version IDs, CAR references, content hashes, FR015 parent/behavior lineage, FR044 resumable case semantics.
- **Small adaptation:** common asset manifest; evidence relation types; explicit epistemic and lifecycle statuses; deterministic scope/freshness validator; query/index over receipts.
- **New research/engineering:** strategy asset compiler, eligibility gate, registry service, evidence-aware retrieval benchmark, strategy-runtime loader and dynamic market matcher.
- **Do not do yet:** deploy GraphRAG or a hosted vector DB; let LLM summaries replace source evidence; merge all project memory into one pool; infer strategy qualification from stars, metrics or semantic similarity; allow knowledge retrieval to grant permissions.

## 8. R23 conclusions

1. Knowledge retrieval and strategy eligibility are different subsystems. Keep them separate.
2. The most valuable first feature is not embeddings: it is a canonical asset contract that preserves evidence, scope, negative results, contradictions and lifecycle.
3. The asset registry must bind every claim to immutable evidence and an explicit provenance chain; hashes without trusted binding are insufficient (FR047).
4. Strategy identity needs both syntactic and behavioral fingerprints. FR015 demonstrates that 31 structurally unique candidates can collapse to two behaviors and zero non-constant behaviors on the fixed fixture.
5. Research assets must carry validity domains. Similarity does not authorize cross-market, cross-period, cross-venue or cross-capital transfer.
6. The program should retrieve candidates, then deterministically qualify/reject them. It must be able to abstain.
7. The current V0.9 registry can mark assets as research-, simulation-, virtual- or shadow-eligible only. Real execution eligibility is a reserved future state, unreachable until a separate authorization process.

No new services were installed, no paid resources used, no real market orders or private endpoints touched, and no PRD acceptance state changed.

## 9. Next engineering sequence
P0: add the common asset manifest and JSON schema to the repository; map a small sample of FR015/044/047/R21/R22 assets.
P1: implement deterministic validator for required fields, hashes, trusted references, scope, expiry, status and invalidation relations.
P2: add structured/keyword retrieval and evidence bundle output.
P3: run E01 blind benchmark; only then decide whether vector retrieval/graph query is justified.
P4: add strategy-specific contract and eligibility gate, initially allowing only synthetic/historical/virtual/shadow modes.
P5: connect approved assets to the virtual market matching engine; log exact asset version/hash for every strategy decision.
P6: monitor drift, stale evidence, contradicted claims and strategy failures; suspend assets automatically with an auditable reason.
All steps remain within current read-only/virtual-only PRD boundaries.

R23 status: external survey and engineering-evidence review complete; proposed contract and qualification design complete; retrieval efficacy experiment HOLD; production implementation NOT_RUN. R24 should research and design the console/experiment management around this actual asset and decision lifecycle, not just a static report viewer.
