# DF-FR V0.9 R23-R2 — Research-to-execution compiler
2026-12-26. Retrospective archival of chat research, reconstructed in substantive form rather than verbatim. Prior chat claimed external investigation; its citations were not independently recovered in this archival pass. No new experiment or implementation was run.
## Scope
Public read-only market feeds, virtual accounts only. Original R23 dual RKA/ESA registry retained. Gap: knowledge must change program behavior, not merely be retrieved.
## Literature leads
Workflow Run RO-Crate (https://www.researchobject.org/workflow-run-crate/), W3C PROV (https://www.w3.org/TR/prov-dm/), Feast (https://docs.feast.dev/), OpenLineage (https://openlineage.io/), PBO and DSR (Bailey et al.; Bailey and López de Prado). Research search history, failed trials, parameter changes, holdout reuse and post-hoc hypotheses must be retained. These leads require source verification before engineering acceptance.
## RKC candidate
Deterministic Research Knowledge Compiler: RKA -> typed intermediate representation -> evidence, statistical, scope, risk and permission checks -> ESA or constraint assets -> DMSA/CLAM -> virtual execution -> feedback -> research. Asset types: market laws, features, strategy rules, applicability, failures, capacity, risk, simulation bias, research methods and unresolved hypotheses. Not all research produces trading rules.
## Temporal correctness
K_i=(H_i,E_i,D_i,T_i,V_i): hypothesis, evidence, validity domain, time and validation. Record event_time, observed_at, discovered_at, qualified_at, invalidated_at. At t use only assets with q_i <= t < r_i (infinite r if not revoked), compatible domain and valid gates. Separate current-strategy historical backtest from historical laboratory knowledge replay; the latter must exclude later discoveries. Preserve recorded-time and effective-time distinctions.
## Market matching
State x=(volatility, liquidity, trend, funding, cost). Eligible set S_t={i:x_t in D_i and G_i(t)=1}. Conditional return estimate mu_i(x,a) depends on capital a. Optimize w^T mu - lambda w^T Sigma w - C(w,x) subject to capacity, exposure, liquidity and joint risk; allow zero allocation. Candidate formulation, not proven profitable.
## Negative knowledge assets
NKA records failed conditions, causes, evidence and revalidation triggers. Example (synthetic only): trend strategy fails in low liquidity/high volatility because slippage overwhelms expected return; restrict matching and duplicate experiments until cost conditions change. Failure is scoped, not permanent universal prohibition.
## Feedback and research allocation
Research -> compilation -> virtual execution -> anomaly -> hypothesis -> experiment allocation -> new research. Candidate priority P(e)=(E[delta U|e]+alpha I(e)+beta R(e))/(C(e)+epsilon), utility improvement, information gain, risk reduction and resource cost; normalization and empirical comparison needed.
## Engineering evidence (from prior R23, not newly reverified)
FR015: 48 attempts, 31 unique structures, 2 behavior fingerprints, zero nonconstant behavior, PnL NOT_RUN. FR044 bounded deterministic resume, not cross-host guarantee. FR047 coherent wrong-payload counterexample: hashes alone not trusted binding. FR048 console aggregation, FR051 virtual accounts/risk presentation, CAR transport and AEM navigation are reusable, not strategy qualification.
## Reuse
Git/CAR, PROV concepts, JSON Schema, SQLite FTS5 initially; RO-Crate and Feast candidates; OpenLineage, DVC and MLflow conditional; GraphRAG deferred pending measurable need.
## Falsifiable experiments (NOT_RUN)
E03 deterministic compilation of identical asset; E04 reject future knowledge in replay; E05 negative-knowledge ablation and repeated failures; E06 reject incompatible market transfer; E07 revoke eligibility and prevent subsequent use; E08 four arms: static strategy, research without execution feedback, one-way research-to-execution, full bidirectional loop. Equal data, compute, initial strategy, costs and risk. Measure out-of-sample stability, virtual risk-adjusted returns, repeated failures, invalidation latency, useful assets per compute. No claim of superiority before results.
## Status
Candidate design only. No real orders, paid services, new implementation or new empirical evidence. Original R23 remains intact. R24 should study console/experiment management for the full lifecycle.
