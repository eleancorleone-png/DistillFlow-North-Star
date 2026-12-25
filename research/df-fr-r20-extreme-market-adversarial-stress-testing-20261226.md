# DF-FR V0.9 R20 — Extreme markets, tail risk and adversarial stress testing
2026-12-26 | Literature survey and engineering-evidence review complete; empirical acceptance HOLD.
Baseline: https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/vision/prd/DF-FR-PRD-V0.9-BINANCE-FIRST-DYNAMIC-BASELINE.md
Predecessors: R01–R19 and R26. Virtual research only; no paid data/services, no real orders, no extra data/API spend, no restricted Binance data/model training or derived labels; alpha decisions >=1 minute; default long/cash <=1x; zero LLM runtime. This is research/design, not a PRD amendment or proof of profitability.

## 1. External research and primary sources
- Rocco, “Extreme Value Theory in Finance: A Survey” (2013), https://doi.org/10.1111/j.1467-6419.2012.00744.x and Bank of Italy working paper https://www.bancaditalia.it/pubblicazioni/qef/2011-0099/QEF_99.pdf . EVT applications include distribution testing, VaR/ES, portfolio allocation and contagion/dependence under stress. EVT concerns asymptotic tail behavior; finite-sample threshold and dependence remain practical constraints.
- Longin, “From Value at Risk to Stress Testing: The Extreme Value Approach” (2000), https://doi.org/10.1016/S0378-4266(99)00077-1 . EVT is a framework for extreme-return tails, not a generator of the causal market mechanisms producing a crash.
- Candia & Herrera, dynamic EVT review (Journal of Empirical Finance, 2024), https://doi.org/10.1016/j.jempfin.2024.101488 . Review reports regime-switching approaches among best comparative forecasts; time-series models better for individual VaR point forecasts and marked point process approaches for individual ES forecasts in their study. This is evidence from the reviewed datasets, not a universal ranking.
- Basel Committee / BIS market-risk framework https://www.bis.org/committees/bcbs/basel-framework/standard/mar?allChapters=true defines ES as average losses beyond a confidence-level VaR and recognizes liquidity horizon. Basel FRTB moved from VaR to stressed ES and incorporates varying liquidity horizons: https://www.bis.org/media-releases/20160114-revised-framework-market-risk-capital-requirements-issued-basel-committee . Regulatory capital rules are not a direct template for a personal virtual research lab, but substantiate that tail severity and liquidity horizon must both be modeled.
- Conditional Drawdown-at-Risk: Chekhlov, Uryasev & Zabarankin, “Portfolio Optimization with Drawdown Constraints” (2003/2004), https://www.math.columbia.edu/~chekhlov/ChekhlovUryasevZabarankin--2003.pdf and https://doi.org/10.1142/9789812562586_0013 . CDaR is a tail measure over the underwater/drawdown curve; maximal and average drawdown are limiting cases. It complements return-loss ES rather than replacing it.
- Flash-crash/liquidity: Kirilenko et al., “The Flash Crash: High-Frequency Trading in an Electronic Market” working paper https://www.repository.cam.ac.uk/bitstream/handle/1810/304244/KirilenkoFlashCrash.pdf . FCA participant study https://www.fca.org.uk/publication/research/research-note-participants-behave-flash-events-evidence.pdf found participant responses heterogeneous; some participants continued passive liquidity provision, others traded aggressively with price movement. Boulton et al. (2014) https://doi.org/10.1016/j.jfi.2013.06.002 reports wider spreads and lower quote depth around the event. Lo & Hall, limit-order-book resiliency (2015), https://doi.org/10.1016/j.jedc.2015.09.012 finds liquidity shocks adversely affect liquidity dimensions, with replenishment generally occurring quickly in studied data. Avoid simplistic “all market makers disappear” assumptions.
- ABIDES: Byrd, Hybinette & Balch, “Towards High-Fidelity Market Simulation for AI Research” (2019), https://arxiv.org/abs/1904.12066 . Discrete-event, message-based agent simulator; supports many interacting agents and pairwise network latencies; exchange model based on published NASDAQ ITCH/OUCH protocol. Original https://github.com/abides-sim/abides ; ABIDES-JPMC public repository https://github.com/jpmorganchase/abides-jpmc-public was archived June 2 2025 (read-only). ABIDES is equity-market oriented; not a drop-in Binance perpetual simulator.
- ABIDES-Gym paper https://arxiv.org/abs/2110.14771 and related repositories provide Gym/RL integration, but validate current maintenance and dependencies before adoption.
- Mesa official documentation https://mesa.readthedocs.io/stable/index.html ; repository https://github.com/mesa/mesa . General-purpose Python ABM framework, Apache-2.0 according to docs; modular agents, scheduling, data collection and visualization. Mesa is an agent-based modeling toolkit, not an order-book exchange or high-fidelity market simulator. Mesa 4 is in active development; stable docs distinguish stable release from pre-release.
- CDaR implementation reference: scikit-portfolio https://scikit-portfolio.github.io/scikit-portfolio/efficient_cdar/ . Use as independent formula/reference, not assumed production dependency.
- Additional systemic contagion literature: Rocco survey above and BIS conference proceedings https://www.bis.org/cgfs/conf/mar02.pdf discuss multivariate extremes and tail dependence under stress. Dependence measured in calm regimes should not be assumed stable in a crisis.

## 2. Existing engineering evidence reread
- V0.9 PRD current fixed revision https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/vision/prd/DF-FR-PRD-V0.9-BINANCE-FIRST-DYNAMIC-BASELINE.md : live trading false; no extra paid data/API; virtual research core; explicit non-goal of sub-minute/tick/HFT; real Binance data only if legal and available; no leverage by default; cost, liquidity, stress and risk controls required; formal acceptance not run.
- FR040 receipt https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-040-receipt.json : 1,000 synthetic cases / 100M valid events / 80.226398954 seconds / peak RSS 3,551,356 KiB; cgroup limits UNKNOWN; real_data=false; rank NOT_RUN. Scope explicitly excludes dynamic fill/liquidity realism, real markets, prediction and investment effectiveness. This is bounded synthetic throughput, not stress realism.
- FR044 https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-044-receipt.json : 8 synthetic cases / 4,096 events; process interruption after 3 committed cases, new process computed only 5 missing, repeat resume computed 0, exact result equality. Case-level atomic recovery only; simple constant true/false ASTs and limited synthetic families.
- FR047 https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-047-receipt.json : counterexample shows swapped payload with matching aggregate totals and self-consistent digest could pass structural verifier while failing trusted ledger equality. Stress scenarios and tail-risk claims require trusted source-task-input-output binding, not hashes alone.
- FR015 https://github.com/eleancorleone-png/DistillFlow/blob/090674696e9fcf47f8613bd82bee1d286bab575d/research/financial-lab/DF-FR-015-receipt.json : 31 typed AST candidates but only two distinct behavior fingerprints on synthetic rows; adversarial scenario and strategy populations must also measure behavioral diversity, not just candidate count.
- R19 research https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/1e2794864ce37c748b702dd6aee81ca32287387d/research/df-fr-r19-backtest-overfitting-multiple-testing-20261226.md : immutable full trial ledger, lockbox isolation, purged temporal validation, selection correction, multiple testing and evidence integrity. R20 stress families must be frozen and not repeatedly tuned against the final stress holdout.
No new simulation was run, no latest FR051 receipt was verified, and no real market data was downloaded.

## 3. Risk concepts and mathematical contracts
Let loss L be positive for loss and confidence level q.
- VaR_q(L)=inf{l:P(L<=l)>=q}. VaR is a quantile, not the mean beyond the quantile; it can conceal tail severity.
- ES_q(L)=E[L | L>=VaR_q] for continuous distributions; for atoms/discrete distributions use the coherent quantile-integral definition ES_q=(1/(1-q)) integral_q^1 VaR_u du to avoid conditional-tail ambiguity.
- Stress VaR is a historical/regime-conditioned VaR over a defined stress window; it is not a universal single estimator. Record stress period selection, horizon, scaling and whether it is filtered/conditional. Basel FRTB uses stressed ES rather than SVaR as the core IMA measure; do not conflate labels.
- EVT POT: choose threshold u; excess X-u conditional X>u modeled by Generalized Pareto distribution with shape xi and scale beta, under suitable regularity. Tail estimate depends on threshold stability, exceedance count, declustering, stationarity and dependence. xi>=1 implies unbounded theoretical mean excess and conventional finite ES does not exist under fitted GPD; xi<1 required for finite mean tail. Confidence intervals and threshold sensitivity are mandatory.
- Block maxima GEV can complement POT but wastes non-maximum observations; POT often uses more tail observations but threshold selection is delicate. Volatility filtering/regime conditioning can help time-varying tails but can also leak or overfit.
- CDaR: drawdown D_t=1-W_t/max_{s<=t}W_s for wealth W_t (state whether arithmetic or relative/log convention). CDaR_q is tail mean of drawdown observations beyond drawdown-at-risk, over a defined path/scenario population. Unlike ES it captures path dependence and time-underwater; report max DD, duration, recovery time and CDaR together.
- Tail dependence: linear correlation is insufficient. Use conditional exceedance/co-exceedance, tail dependence coefficients where estimable, copula or multivariate EVT with uncertainty. Crisis dependence may strengthen or change sign; sparse joint extremes make estimates unstable.
- Liquidity-adjusted loss must include spread, depth, fill probability, partial fills, queue priority assumptions, market impact, liquidation horizon and forced unwind. If order-book depth or queue data are unavailable, classify the result as scenario assumption/UNKNOWN rather than empirical fill truth.

## 4. Extreme-market generator: multi-layer design
Build scenario families from empirically observed stylized facts and explicitly marked synthetic mechanisms:
A. Marginal shocks: heavy-tailed returns, skew, jumps, gaps, volatility clustering, volatility-of-volatility, price limits/halts where relevant.
B. Dependence shocks: correlation convergence, tail dependence, common factor jump, basis dislocation, cross-asset contagion, funding/mark-index divergence.
C. Liquidity shocks: depth haircut, spread widening, cancellation burst, replenishment delay, queue depletion, one-sided book, temporary no-fill, market impact convexity.
D. Participant shocks: market-maker inventory constraints, correlated deleveraging, momentum/herding, forced liquidation cascade, latency asymmetry, strategic spoof-like order cancellation as a synthetic adversarial mechanism (do not claim illegal behavior was observed).
E. Infrastructure/exchange shocks: feed delay, stale mark/index, partial outage, sequence gap, rejected/cancelled orders, rate limit, delayed funding event, precision/lot-size changes only if historically/officially grounded.
F. Compound paths: price gap + depth collapse + funding shock + correlated liquidation + delayed recovery. Test ordering and duration; independent one-factor shocks are insufficient for joint failure.
Generator modes: (1) historical replay with legal source and exact timestamps; (2) calibrated bootstrap/block resampling; (3) EVT tail extrapolation with uncertainty; (4) agent-based endogenous simulation; (5) designed adversarial perturbation. Label source and calibration status separately. Synthetic stress must not be mislabeled as observed market frequency/probability.
Use scenario graph/grammar, not a single severity scalar. Record scenario ID, causal mechanism, shock vector, onset, duration, recovery, seed, calibration evidence, plausibility rationale, severity, and intended falsification target.

## 5. Adversarial market and ABM design
- ABIDES candidate for detailed discrete-event interaction, order messages, latency and strategic agents; likely useful as a reference engine or isolated microstructure challenger. It models NASDAQ-like equity rules, not Binance perpetuals, and its original/JPMC repository status differs. Any use requires exchange-rule adapter, perp funding/mark/index/margin/liquidation model, timestamp/latency semantics, tests and license/dependency audit.
- Mesa candidate for higher-level market ecology: agents such as passive liquidity providers, aggressive takers, trend followers, arbitrageurs, inventory constrained dealers, liquidation agents and risk managers; networks/contagion and policy experiments. It does not provide a realistic order matching engine by itself. Combine with a separately validated event/order-book kernel only if integration has clear benefit.
- Adversarial agent behaviors should be bounded, interpretable and parameterized: withdraw/replenish liquidity; widen quotes; reduce order size; synchronize cancellations; react to volatility; inventory limit; cross-asset risk limits; latency; forced deleveraging. Include benign, stress-responsive and malicious-like synthetic agents, but never claim they represent actual participants absent evidence.
- Avoid unconstrained RL as the initial stress generator: it can exploit simulator bugs, create implausible states and overfit the strategy being tested. Start with designed mechanisms, calibrated ranges and red-team search under hard plausibility constraints. Keep a held-out scenario family hidden from strategy development.

## 6. Strategy resilience protocol
For each frozen strategy and cash/benchmark baseline, evaluate same exogenous scenarios and paired random seeds. Keep all risk, capital, cost and position limits fixed. Report:
1. net return and drawdown path;
2. VaR/ES at predeclared confidence and horizons;
3. max drawdown, CDaR, drawdown duration/recovery;
4. liquidation/forced-exit probability under simulator assumptions;
5. fill ratio, partial-fill ratio, slippage, spread, impact, unfilled exposure;
6. margin headroom and gap-through-liquidation loss if perp mechanics are in scope;
7. stress recovery and time-to-recover;
8. strategy rank stability and joint failure with other strategies.
Never condition outcome only on filled orders: unfilled opportunity cost and residual exposure remain in accounting. Do not compare strategies using different stress severity or unequal execution assumptions.

## 7. Contagion and common failure
R15 portfolio correlation and copula studies need a stressed extension. Build a directed dependency graph across strategies, assets, venues, collateral, funding and liquidity providers. Test:
- correlation/conditional dependence shift under stress;
- shared factor and common position crowding;
- same-side forced liquidation and collateral haircut;
- cross-margin/collateral and basis shocks if modeled;
- market-maker inventory and quote withdrawal feedback;
- funding rate/mark-index feedback;
- delayed information and asynchronous reaction.
Report marginal risk, joint tail loss, conditional loss, co-exceedance, portfolio ES/CDaR, contribution to joint tail and scenario-specific dependency. Diversification estimated only in calm conditions is not a reliable crisis hedge.

## 8. R17–R19 integration and scientific controls
- R17 allocates compute to uncertainty/falsification/coverage, but mandatory severe scenarios and random stress audits receive reserved budget. Do not let acquisition function select away inconvenient crises.
- R18 preregisters mechanisms and causal graphs. Stress tests are interventions within the simulator; results establish simulator-conditional mechanisms, not real-world causal claims.
- R19 freezes scenario families and final lockbox; all tried generator/strategy variants logged; apply multiple-testing correction to claims, not just strategies. Do not repeatedly tune thresholds on the stress holdout.
- R16 surrogate models can triage low-cost screening only after fidelity calibration; never use surrogate tail estimates as final risk evidence without high-fidelity validation.
- R14 capacity and R15 joint risk integrate with liquidity/contagion; R08 regimes condition stress scenarios but regime labels and generator calibration must be fitted without test leakage.

## 9. Proposed experiments (not executed)
E01 EVT POT: planted GPD tails, threshold stability, xi/scale recovery, finite-sample bias and ES coverage; compare empirical historical, block maxima, POT and filtered POT.
E02 regime-conditional tails: calm/stress mixture, volatility clustering and regime shifts; test tail forecast calibration and drift.
E03 VaR/ES backtests: exception frequency, ES severity, dependence-aware uncertainty and multiple horizons.
E04 CDaR: path shapes with equal terminal return/ES but different drawdown duration and recovery; verify exact formula and optimizer constraints.
E05 liquidity cascade: depth withdrawal, spread expansion, cancellation, queue depletion, replenishment delay and impact; compare independent vs correlated shocks.
E06 compound shock and liquidation: price gap + liquidity collapse + funding/mark-index basis + margin threshold; verify no impossible fills or negative accounting inconsistencies.
E07 ABIDES feasibility spike: run reference configuration, map agent/event/latency abstraction, compare engine throughput and protocol gaps; no direct Binance equivalence claim.
E08 Mesa ecology spike: implement minimal agent population and dependency graph, test scenario reproducibility and compare with hand-calculated oracle.
E09 contagion/common failure: calm vs stressed dependency matrices, shared exposure and liquidation cascades; evaluate marginal and joint tail.
E10 adversarial red-team: bounded scenario search against frozen strategies, independent plausibility review, hidden scenario-family holdout and anti-exploit tests.
E11 full resilience comparison: strategy set vs cash and static baselines, same seed and cost/risk assumptions, report tail metrics and scenario coverage.
E12 evidence/recovery attack: FR047 trusted binding attacks, FR044 interruption/restart, duplicate scenario IDs, seed reuse, altered shock vector and fabricated self-consistent digest.
Metrics: VaR/ES coverage and severity, POT threshold stability, CDaR/max DD/duration, joint tail/co-exceedance, liquidity shortfall, liquidation error, scenario plausibility, false alarm and missed-tail rates, robustness rank, compute/time/memory and evidence integrity.

## 10. Adoption order and boundaries
P0: implement no new engine yet. Define loss/return and drawdown contracts; deterministic scenario schema; stress matrix and paired-seed test plan; baseline VaR/ES/CDaR calculations with unit tests; explicit UNKNOWN for unavailable order-book evidence; trusted evidence binding.
P1: EVT POT and regime-conditioned tail estimation; historical replay plus designed compound scenarios; liquidity/cascade mechanisms; independent stress holdout.
P2: ABIDES as microstructure reference/challenger and Mesa for high-level agent ecology only after small feasibility spikes and exchange-rule gaps are documented. Neither is assumed to replace the current FR simulator.
Do not add tick/sub-minute strategy alpha; discrete-event simulator may model order mechanics, but strategy decision horizon remains PRD >=1 minute. No real trading, leverage authorization, paid data or Binance account access.
ABIDES is not Binance-specific; Mesa is not a matching engine. EVT estimates tail behavior under model assumptions, not deterministic worst-case bounds. ES does not describe drawdown duration; CDaR does not describe every gap/forced-liquidation loss. Stress VaR label must be precisely defined. A synthetic adversarial scenario has no empirical probability unless calibrated. Survey and engineering review only; no package install, no license audit, no new market data, no financial experiment, no PRD/code changes.
Research progress: R20 of 26 completed (R01–R20 and R26 archived; R21–R25 remain). Recommended next R21: real-market read-only shadow feedback and simulator-to-market discrepancy, under existing PRD data/permission constraints.