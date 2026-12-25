# DF-FR V0.9 R25 · 全局组件选型、集成与替换

2026-12-26（北京时间）｜研究结论已形成，独立设计复核已完成。产品集成、正式验收与 G2 均未通过本轮改变。本文不修改 PRD、产品代码或授权。

**先修资格判断和结果绑定，保留现有双层引擎。** 快筛沿用 FR040，精验保留固定 rc11 的受限回放环境，结算每个事件只允许一个写入方。R25 找到的首个实质缺口是无证据且已被证伪的策略可以通过现有结构校验。本轮还发现，若直接按测试状态计数，会把 6 个正确拒绝的用例当成已结算。新框架无法代替这两项业务判断。

[机器可读来源与版本清单](./df-fr-r25-global-component-selection-20261226-evidence.json) · [离线复核输入、完整探针和输出](./df-fr-r25-global-component-selection-20261226-probes.md) · [下阶段任务](#r25-p0)

### 证据口径与版本

- **项目原件**。读取北辰固定提交 `73d68307a70ccd11da3d6cc7d59e6e34923e78a8` 的 26 份指定研究正文、策略研究索引、R26 增补及两份前置综述。下表首列逐项链接。R23-R2 为事后重建，沿用设计假设，原聊天引用链未恢复。R26 已有正文，下一步不重复排队。
- **需求权威**。对照 [vision-archive 旧稿](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/vision/prd/DF-FR-PRD-V0.9-BINANCE-FIRST-DYNAMIC-BASELINE.md) 与 [Owner 修订](https://github.com/eleancorleone-png/DistillFlow/blob/93fa78815419ac03ba5a61698e5be8a52673d66e/vision/prd/DF-FR-PRD-V0.9-BINANCE-FIRST-DYNAMIC-BASELINE.md)。后者为检得的 12 月 26 日最新明确修订，位于独立分支 owner/df-fr-prd-real-execution-goal-20261226，不能假设已合并。保留未来阶段 C 目标，当前只做 A 的虚拟闭环，B 的独立长期影子验证待执行。首期仅 Binance 许可范围内的公开只读数据，策略信号与决策间隔至少 60 秒，允许更细粒度模拟。无凭据、私有接口、真实交易、训练、额外费用或权限变更。阶段 C 须另有 PRD、明确书面授权、安全审查和验收，当前不设计或连接真实交易网关。
- **工程原件**。解析 55 份回执、诊断或资格记录，覆盖 FR001–051 每个编号，包含 A/B 和浏览器子记录，非 55 项通过。FR049–051 取自 DistillFlow 的 [vision-archive 固定快照](https://github.com/eleancorleone-png/DistillFlow/tree/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab)，勿在 PRD 修订分支推断最新工程状态。机器清单给出每件原文路径、commit、blob 及记录状态。未把同一成果的不同投影算作独立实验。
- **文献**指本轮查阅的上游资料，**原回执**指既往执行记录，**本轮实测**只限下述离线检查。矩阵、架构、阈值建议和实施顺序均是**推导与提案**。HOLD 为缺必要证据，NOT_RUN 为尚未执行，UNKNOWN 为值未知，N/A 为不适用。没有部署、引擎重跑、行情下载、收益或净增益主张。

## 1　哪些证据改变了决策

|原回执|对选型的影响|
|---|---|
|[FR011](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-011-receipt.json)、FR012、FR013、FR020、[FR042](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-007-DF-COMB-042-receipt.json)|有界现货 REST 连续性 1,001 条与合成 SQLite 入库、原生回调分开。它们没有组成一条持久真实行情回放。FR042 实际宿主上下文被拒绝，保持拒绝，不能靠提权解除。|
|FR015、[FR016](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-016-receipt.json)、FR018–022、FR032–035|FR015 有 48 次尝试、31 种结构、2 种行为、0 动态。改变合成场景后 FR016 有 11/31 候选至少一次动态，28/124 个候选与场景组合动态。FR034 留出组合的两臂均 7 类，Hamming 总和 6,894 与 6,538，无法证明增强。先换面板与判据，保留受限生成器。|
|[FR025](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-025-receipt.json)、FR003/004|17 个合成容量案例中 80 次成交、27 次部分成交。保留 IOC、费率和预算反例，尚无现实深度、队列或大额成交校准。|
|[FR040](https://github.com/eleancorleone-png/DistillFlow/blob/93fa78815419ac03ba5a61698e5be8a52673d66e/research/financial-lab/DF-FR-040-receipt.json)、FR043–[046](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-026-DF-COMB-046-receipt.json)|1,000 任务、1 亿有效事件、80.226398954 秒、峰值 3,551,356 KiB，仅单次合成快筛。FR044 恢复 8 案时补 5，重复补 0。FR046 逐行一致但耗时中位数比 0.994894，方向不稳，拒绝替换。FR005 的双工慢于单工也是反证。|
|[FR047](https://github.com/eleancorleone-png/DistillFlow/blob/93fa78815419ac03ba5a61698e5be8a52673d66e/research/financial-lab/DF-FR-047-receipt.json)、FR048–051|一致地交换或复制载荷仍可能通过结构检查。预期映射必须独立于工作进程。FR037 旧私有静态版本与 FR051 本地候选分开。FR051 已处理旧标题问题，下一项显示修订是分钟标签、成交时序和热身说明。|

### 本轮实测与独立反例

离线读取 [FR049](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-049-receipt.json) 压缩结果、[FR050](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-050-receipt.json) 的 [原始 JSONL](https://github.com/eleancorleone-png/DistillFlow/blob/0c88639fd806310ad6062f75fa96af41690889a3/research/financial-lab/DF-FR-050/native-cases.jsonl) 与 [FR051](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-051-receipt.json) 的 [投影](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-051/projection.gz.b64)。解压后两份 JSON 为 743,607 和 765,950 字节，三项 SHA-256 均与固定证据相符。最终探针在两个新进程中输出逐字节相同。另从北辰提交 `9cbb2d8c0605fd205b47801bf4279c6421c7900b` 重新取出附录中的探针文本，本地第三次运行与先前输出逐字节相同。

1. **投影与风险**。156 个唯一账户全部字段及 11 个控制用例分别相等。按 18,876 点整数权益，用分数独立重算每户终值收益和逐点历史峰值最大回撤，156/156 精确相符。每户 121 点含初始点和 5 点热身，时标 t 对应分钟收盘标签，模拟成交在 t+1 ms，显示成交后含费估值。不能用它当分钟内回撤、可成交价或组合净值。未从原始成交再次生成全部权益点。
2. **结算**。由两笔成交、已记录佣金和剩余头寸重算 11 个钱包，全相符。其中 4 个方向费率组合、1 个重复发布仅结算一次、6 个拒绝且无资金流水。首例余仓 0.06、费率 0.001，合成指数 900 给出 −0.054 与钱包 10000.205600。若代入标记价 1100 则为 −0.066 与 10000.193600，差 0.012。五个有效案例绝对差相同。FR050 实际为原生回放加 FR003 模块，没有使用原生 FundingRateUpdate。费率重复发布并未让原生边界访问两次。拒绝案例的零入账不能作为观测零费率。单独记录 test_verdict、business_outcome、accounting_validity、eligibility。
3. **资格反例**。[契约 v0.1](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/schemas/research-asset-contract-v0.1.json) 配 jsonschema 4.26.0。实盘标志 true 和 59 秒均被拒。已证伪且自报 shadow_eligible 的空证据策略却能通过。即使显式传 FormatChecker，本环境没有注册 date-time，坏时间也通过。[上游行为说明](https://python-jsonschema.readthedocs.io/en/v4.26.0/validate/)支持按格式检查可用性。保留结构层，禁止用其单独放行。启动自检必须运行坏时间向量，缺功能即拒绝晋级。
4. **故障注入**。SQLite 3.55.0 本地 WAL，FULL 同步，子进程在提交前或提交后未确认即退出。前者重送补写，后者识别重复，两者异额重送均冲突，最终整数余额 9,999,946、效果和水位各 1，完整性检查通过。仅两个退出点、单键、单写者。未证明掉电、竞争、多机或引擎内存恢复。
5. **检索与时间**。对 [1,−1,2,−2] 基点和十倍序列，相关系数 1，SciPy 一维 Wasserstein 距离 13.5 基点。单靠形状会漏掉风险尺度。pandas 在可用时刻 50、61 对决策 60、120 后向连接得到 [0,1]，只验证此最小样例。

独立审查席直接核对修订 PRD、Schema、FR050 日志与 FR051，提交了价格口径、确认丢失、拒绝误晋级、撤销后恢复旧状态四类反例。已纳入下文。该审查覆盖关键设计和原件，未独立重跑本轮全部探针，更未构成正式产品验收。

## 2　全局组件矩阵

下表为本轮判断。迁移成本按变更范围估计，低为离线适配或增量验证，中为新增状态、转换或隔离环境，高为更换账本语义、跨服务运维或重新校准。未测工时和费用。每个挑战者均须通过第 6 节的共同退出条件。

|研究与 PRD|默认组合与复用|替换或推迟条件|成本|
|---|---|---|---|
|[R01](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r01-binance-data-coverage-20261225.md) M1/M6 C02–03|官方数据规范，FR010 分页、FR012 清单、FR013 回放适配|先修时间单位和来源资格。扫描瓶颈实测后才比 DuckDB/Parquet，暂缓 CCXT 全套接口|中|
|[R02](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r02-simulation-engines-20261225.md) M2–5 C06|FR040 快筛、rc11 精验、独立整数与有理数参考计算|保留差分接口。LEAN 仅作候选，VectorBT 移出默认分发，Freqtrade 不承担逐笔账|高|
|[R03](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r03-perpetual-accounting-20261225.md) M3–4 C08|保留 FR003/050 合成结算，规则表指定唯一写者|原生替代须逐边界、历史规则、重送与对账全过，切换前禁双扣|高|
|[R04](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r04-liquidity-impact-capacity-20261225.md) M2/M10|FR004/025 走档、IOC 部分成交、拒单与预算|有许可的深度及延迟证据后影子对跑 HftBacktest，不能用回放证明内生冲击|高|
|[R05](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r05-synthetic-markets-20261225.md) M5 C11|确定性用例、外生分块重采样、压力场景分层|交互冲击确有可校准目标再评 ABIDES，暂缓生成模型|中|
|[R06](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r06-synthetic-real-validation-20261225.md) M5/M6|NumPy/SciPy 量纲、尾部、依赖和跨市场迁移检验|真实对真实差异作标尺，合成对真实越界限用，不补算真实覆盖|中|
|[R07](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r07-parallel-simulation-efficiency-20261225.md) M7–8|只读共享数据、分片、受限进程、FR044 恢复|FR046 不采用。先定位瓶颈，GPU/JAX/Ray 须覆盖传输编译及恢复全成本|中|
|[R08](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r08-market-regime-discovery-20261225.md) C12|已闭合窗口、可得时点、固定趋势/波动/流动性分层|隐状态模型延后，禁用未来平滑标签，检查前缀不变性|低|
|[R09](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r09-market-experience-retrieval-20261225.md) C12|按时点筛合格历史，再 NumPy 精确近邻，保留绝对尺度|用召回率和延迟挑战精确法，暂不建向量库或 GraphRAG|低|
|[R10](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r10-dynamic-strategy-selection-20261225.md) C07/12|现金、静态、保持、全信息专家基线与切换成本|只在反馈确实部分可见时比较 bandit，虚拟反事实不可冒充实际成交|中|
|[R11](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r11-market-strategy-coevolution-20261225.md) C10/11|代表性、挑战、压力市场隔离，保留历史对手|同预算交叉对战优于固定场景才加共同进化，压力发生率不作真实概率|高|
|[R12](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r12-symbolic-strategy-discovery-20261226.md) M12 C19|DEAP 受限类型树、固定语法、随机搜索对照|仅生成候选，解释器隔离。拒绝任意代码与改变风险规则的表达式|中|
|[R13](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r13-quality-diversity-financial-niches-20261226.md) M12 C13|结构去重与冻结面板行为去重分开，先网格档案|ribs 须在同预算提高合格行为覆盖且无风险退化，禁止用留出集定义格子|中|
|[R14](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r14-capital-capacity-clam-20261226.md) M10 C13|CLAM 按资金档、流动性、费率与证据期限存容量曲线|仅合格区间内使用，成本拐点或漂移时降档重验，禁止余额推 VIP|中|
|[R15](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r15-complementarity-joint-risk-20261226.md) C07/12|共同时间轴净回报、联合尾损、共败及组合约束|独立账户不能直接相加。组合共享流动性需单独重放|中|
|[R16](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r16-unified-suitability-surrogate-20261226.md) C12/13|适用域硬过滤、分组经验值和不确定性，域外弃权|代理模型只可作为后续研究候选。当前无训练，不能用预测覆盖风险门|中|
|[R17](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r17-active-research-resource-allocation-20261226.md) M9/12 C16|固定配额、随机和轮转基线，登记失败与资源|证明确有昂贵搜索瓶颈再试 Optuna，保留探索额及同预算对照|低|
|[R18](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r18-scientific-discovery-causal-inference-20261226.md) C01/15|假设登记、因果图、合成已知效应、安慰剂与对照|未识别混杂时只报关联，推迟通用因果库，禁止自行授予资格|低|
|[R19](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r19-backtest-overfitting-multiple-testing-20261226.md) C09 M9|全试验台账、时间切分、块重采样和独立封存|统计前提成立再使用多重校正、DSR/PBO，statsmodels 先用已知向量比对|中|
|[R20](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r20-extreme-market-adversarial-stress-testing-20261226.md) C08/10|冻结跳空、断流、流动性骤降、费率反转与联合冲击|先保留确定性压力矩阵。对抗搜索不得把不可能路径计入现实失败率|中|
|[R21](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r21-readonly-shadow-feedback-sim-to-real-calibration-20261226.md) C14|公开协议、顺序日志、可见盘口重建、只读影子反馈|授权或序列不明就停相关流，重建前不放行。实际成交与队列位置未知|高|
|[R22](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r22-zero-llm-autonomous-research-orchestration-20261226.md) C16 M8–9|标准库任务状态机、本机 SQLite、检查点与事务提交|跨主机等待和恢复成本实证超限才试 Temporal，暂不并装 Prefect/Dagster|中|
|[R23](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r23-scientific-knowledge-assets-research-to-execution-20261226.md) C05/15/17|Git 固定引用、PROV 关系、Schema、SQLite 索引，CAR 仅传递|先以检索正确率与失败重用验证，再决定 FTS5 或 RO-Crate 导出|低|
|[R23-R2](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r23-r2-research-compiler-20261226.md) C12–15|RKA → 受限中间表示 → ESA、约束或失败记录|替换自报资格。未证实、矛盾、过期或撤销阻止激活，保留旧研究|中|
|[R24](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r24-console-experiment-management-20261226.md) M11 C18|FR048/051 投影、私有查询、后端命令分离|先完成实际七域验收。MLflow 只作可选导出，暂缓 Grafana/Dash 全栈|中|
|[R26](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/research/df-fr-r26-zero-maker-fee-20261225.md) M3/M10|按产品、有效期、成交角色和资格逐笔取费|零 maker 只是一档情景。对比撤销优惠、部分成交转 taker、排队落空和现金|低|

## 3　固定版本、许可与兼容性

**文献核查日为 2026-12-26。** 版本固定用于复现或限定对照。未把“有发布页”算作已安装，未将候选版本当成当前最佳安全版本。下列包名链接指向固定发布页。组件许可与行情权利分开审查。

|组件与固定版本|上游许可或本地元数据|兼容性与边界|
|---|---|---|
|[CPython 3.13.5](https://www.python.org/downloads/release/python-3135/) / [3.12.16](https://www.python.org/downloads/release/python-31216/)|[PSF 等随附条款](https://docs.python.org/3.13/license.html)|前者仅复现 FR050 原环境。后者为本轮离线实测，不能装下述 rc11。后续运行环境应另核受支持补丁及回归。|
|[SQLite 3.55.0](https://sqlite.org/releaselog/3_55_0.html)|[公有领域声明](https://www.sqlite.org/copyright.html)|实测 sqlite3 动态报告版本。[WAL](https://sqlite.org/wal.html) 限同宿主文件系统、同时一个写者，跨机不共享 DB/WAL。|
|[nautilus-trader 2.0.0rc11](https://pypi.org/project/nautilus-trader/2.0.0rc11/)|LGPL-3.0-only|Python ≥3.13 且 <3.16。Linux cp313 x86_64 轮包要求 glibc ≥2.34。依旧是 RC，隔离进程、无交易适配器授权。见[固定源码许可](https://github.com/nautechsystems/nautilus_trader/blob/v2.0.0rc11/LICENSE)。|
|[deap 1.4.3](https://pypi.org/project/deap/1.4.3/)|LGPL family, FR015 reports LGPL-3.0-or-later|FR015 与下行 NumPy 各有 cp313 Linux x86_64 轮包。精确源码标签 1.4.3 与 v1.4.3 未解析，发布页只确认 LGPL 家族。具体版本义务按制品复查后才允许打包。|
|[numpy 2.3.5](https://pypi.org/project/numpy/2.3.5/)|BSD-3-Clause + bundled notices|Python ≥3.11，FR015 轮包与本机 cp312 制品分开。仅用整数或独立精确计算确认金额。[源码](https://github.com/numpy/numpy/blob/v2.3.5/LICENSE.txt)。|
|[pandas 2.2.3](https://pypi.org/project/pandas/2.2.3/)|BSD-3-Clause|Python ≥3.9。本机与 NumPy 2.3.5 的后向连接已实测，不能替代完整时序验证。|
|[scipy 1.17.0](https://pypi.org/project/scipy/1.17.0/)|BSD-3-Clause + bundled notices|Python ≥3.11。本机 W1 函数已实测。[源码](https://github.com/scipy/scipy/blob/v1.17.0/LICENSE.txt)，另查 BLAS 等二进制声明。|
|[jsonschema 4.26.0](https://pypi.org/project/jsonschema/4.26.0/)|MIT|Python ≥3.10。Draft 2020-12 已实测，时间格式需额外验证。禁止远程解析任意引用。|
|[statsmodels 0.14.5](https://pypi.org/project/statsmodels/0.14.5/)|BSD-3-Clause|Python ≥3.9。仅计划对照多重检验，尚未与本机 SciPy 联测。|
|[duckdb 1.4.3](https://pypi.org/project/duckdb/1.4.3/)|MIT|Python ≥3.9。仅对同一快照离线扫描。测完 Parquet 转换、内存及总用时再决定。不得成为第二账本。|
|[hftbacktest 2.4.3](https://pypi.org/project/hftbacktest/2.4.3/)|MIT|Python ≥3.11。单独评估 Numba 依赖及可用深度。[重放局限](https://hftbacktest.readthedocs.io/en/latest/order_fill.html)包括不能反映自身市场冲击。|
|[vectorbt 0.28.1](https://pypi.org/project/vectorbt/0.28.1/)|Apache-2.0 with Commons Clause|发布页称 fair-code，含额外限制。R02 的 OSS 称谓需修正，排除默认分发，不安装。即使将来仅作对照也先核适用条件。|
|[ribs 0.8.3](https://pypi.org/project/ribs/0.8.3/)|MIT|Python ≥3.9。仅在行为覆盖有瓶颈时独立比较，不绑定执行链。|
|[optuna 4.5.0](https://pypi.org/project/optuna/4.5.0/)|MIT + third party notices|Python ≥3.8。含第三方声明。只看开发域，不能接触裁判结果。|
|[scikit-learn 1.7.2](https://pypi.org/project/scikit-learn/1.7.2/)|BSD-3-Clause|Python ≥3.10。列为后续方法参照，本期不训练。|
|[temporalio 1.18.2](https://pypi.org/project/temporalio/1.18.2/)|MIT (SDK)|Python ≥3.9。[固定 SDK 许可](https://github.com/temporalio/sdk-python/blob/1.18.2/LICENSE) 不覆盖服务端部署审计，当前无服务依赖。|
|[mlflow 3.5.0](https://pypi.org/project/mlflow/3.5.0/)|Apache-2.0|Python ≥3.10。仅评估脱敏试验导出，未部署 UI、服务器或加载模型。|

**制品核对。** [FR050 工作流](https://github.com/eleancorleone-png/DistillFlow/blob/4926260f9b86a28b793ed42fbb4d63b2cda2df51/.github/workflows/fr-funding-native-integration.yml) 与 [实际锁文件](https://github.com/eleancorleone-png/DistillFlow/blob/4926260f9b86a28b793ed42fbb4d63b2cda2df51/research/financial-lab/fr-funding-native-integration-candidate/requirements.lock) 的 SHA-256 与回执一致。对照 PyPI 下载明细，下列三个 Linux x86_64 cp313 摘要分别出现在 FR050 锁文件和 FR015 回执。没有重新下载这三个轮包，未证明全量平台或共同安装。

|发布制品|SHA-256|
|---|---|
|nautilus-trader 2.0.0rc11 manylinux_2_34|`2b41a192aac9a0047aaf7df24e1618b583fbba52d7c2d7c459172459ab683e6e`|
|deap 1.4.3 manylinux2014 等标签|`7b56cc88b7129332796489eb42f12f1a450ae6112722158a17b5a39c20d72ceb`|
|numpy 2.3.5 manylinux_2_27/28|`11e06aa0af8c0f05104d56450d6093ee639e15f24ecf62d417329d06e522e017`|

**依赖切分。** 研究复核进程用 3.12.16。jsonschema 的本机依赖为 attrs 26.1.0、jsonschema-specifications 2025.9.1、referencing 0.37.0、rpds-py 2026.6.3（本机元数据均为 MIT），另有 typing-extensions 4.16.0（PSF-2.0）。[格式扩展候选](https://pypi.org/project/rfc3339-validator/0.1.4/)为 MIT，当前未装，不能推定加装即合格。精验进程用 FR050 的隔离锁。生成进程用 FR015 组合。三者以规范化文件交换，禁止混装后宣称原基线有效。以 OS、架构、ABI、glibc、编译选项和轮包摘要分别建锁。Windows、WSL2、GPU、全传递依赖、全量安全公告、离线重装、二进制再分发均待核。

**交付门。** 北辰仓库为 [Apache-2.0](../LICENSE)，仅归档研究文本与合成证据索引。保留各包版权、许可、NOTICE、随附依赖及修改记录。LGPL 制品须逐件查源代码提供、修改、用户替换或重链接等适用要求，进程隔离本身不提供许可豁免。发布前生成平台级 SBOM、核验来源和公告、离线重建及回退。许可不明的组件只留研究记录，不进入发行包。其他候选如 LEAN、ABIDES、Grafana 等未进入安装候选集，本轮未对其作版本或许可放行。

### 数据与外部研究依据

- [Binance Vision 条款](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md)与 [API 条款入口](https://www.binance.com/en/about-legal/terms-market-data) 分开。[FR006-A 指向的 API v1.0 四页原文](https://bin.bnbstatic.com/static/cms/cg08ou2ak0tn7mcplvfg/file/357e770240217327e18cb0709bffb5012253c00efaa7b52eb96add4d2fdb99c9.pdf) 本轮已重新读取。该版本 §2.4、§3、§4 涵盖派生物、CC BY-NC-SA 4.0、个人非生产回测与再分发。入口未返回可核对的当前 PDF 绑定，不能由旧版确认现行全部资格。Vision §4.6 对处理方用途、留存和训练另有限制。单独核查地区、处理地点、实际端点、归档与派生物权限。当前仅归档合成结果，不转存受限行情。
- [官方归档说明](https://github.com/binance/binance-public-data)指出从 2025-01-01 起现货归档采用微秒，不推广到其他源。[维护者答复](https://github.com/binance/binance-public-data/issues/371)提示历史 L2 下载缺口，不能从价格桶恢复逐档队列。若日后获准采集，按[现货簿同步规则](https://github.com/binance/binance-spot-api-docs/blob/master/web-socket-streams.md)做快照、增量、断序重建，合约须重核各自协议。
- [USDⓈ-M 资金费率历史](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/rest-api/Get-Funding-Rate-History)提供 fundingTime 和关联 markPrice。[官方资金费率说明](https://www.binance.com/en/support/faq/detail/360033525031)以标记价计算名义价值，并说明结算周期可变。因此必须将 FR050 的指数价合成口径与待验的 Binance 线性标记价规则分成不同规则 ID。字段存在不足以确定全部历史结算细则。对照[USDC 永续活动](https://www.binance.com/en/support/announcement/detail/03180947641b414ebcb9a6c407fe80e2)与 [TradFi 永续变更](https://www.binance.com/en/support/announcement/detail/fef6bd2449a542c8978de7a490b84d7d)，后者从 2026-12-30 08:00 UTC 生效，研究日尚未生效。按公告时刻、适用产品、账户资格及失效时刻建表，不能给所有合约默认免挂单费。无资格证据只做合成敏感性测试。
- [PROV-DM](https://www.w3.org/TR/prov-dm/) 与 [Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/) 支持记录实体、活动、责任者及工作流运行。采用关系语义，真实性仍由可信输入与独立复算建立。[DSR](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551) 和 [PBO](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2326253) 用于审视筛选偏差与过拟合。依赖试验相关性、样本长度、分块等前提，不代替时序隔离和独立留出。

## 4　集成架构与依赖

以一个可信事件账本为准。固定源材料保留在获准地点，工作进程只读分片，查询界面可以从账本重建。两条输入链在资格判断处汇合。

```mermaid
flowchart TD
    S["许可与固定快照"] --> T["时序校验及可用特征"]
    A["研究资产与失败记录"] --> B["受限编译与独立证据核验"]
    B --> Q["资格与撤销校验"]
    T --> Q
    Q --> F["开发域快筛"]
    F --> D["精验与独立对账"]
    D --> V["获准的虚拟候选版本"]
    V --> M["市场匹配与容量风险门"]
    T --> M
    Q --> M
    M --> E["虚拟执行或拒绝"]
    E --> L["事件与效果账本"]
    D --> L
    L --> P["可重建的私有投影"]
    L --> H["开发反馈与新假设"]
    H --> A
```

**接缝与责任**

1. 来源清单在工作进程之外固定 project、task、case、数据与规则版本、适用范围、预期输入摘要、代码、依赖、粒度、种子、预算、允许输出和参考值来源。结果按原始事件重算或比对独立已知量。首次计算未知输出时，不把工作进程自己写的哈希当预期答案。内容摘要采用版本化规范编码，排除摘要字段本身，明确空值、时区、货币、舍入和单位。
2. 每个事件保留 source_id、stream、sequence、event_time、observed_at、available_at、规则生效区间和质量。按可得时间和冻结同刻顺序处理。断序、单位不明、未来费率、陈旧簿或未闭合 K 线触发拒绝或降级。决策与最早模拟成交分离。仅有 OHLC 时不推造盘中成交路径。
3. RKA 为研究知识，ESA 为可执行策略，NKA 为有范围的失败记录。受限编译器只映射允许的语法与版本，分别产出候选、约束、失败或待证假设。另存发现、记录、批准、失效时间与依赖闭包。历史知识重放只用当时已知且已获批准的版本，今天的策略回测必须另标。资格为可信审查结果、市场、时段、规模、成本、风险、权限的交集。缺证、矛盾或撤销优先。入队、恢复、执行和晋级重查依赖撤销代号，提交时原子比较。旧结果保留原判并标当前失效。
4. DMSA 负责按市场状态匹配，CLAM 负责经验证的资金档和生命周期。先过滤，再按相同货币和期限比较扣净执行成本的保守收益、联合尾险与增量切换成本。已经进入净收益的费用不再扣。只有新候选超过冻结的切换门槛且冷却已过才能换仓，已有版本也必须仍有资格。否则保持合格旧版本、降险或空仓。切换计入迁移、未成交与冷却，禁止持仓凭空消失。所有推断与模拟成交分账。
5. 精验账本按可核规则分现货与一种明确线性永续。每笔费用依实际模拟 maker/taker 角色和币种计，撤单、余量和跨档成交独立记录。滑点用方向乘成交均价与决策中价之差，分解延迟、半价差和走档仅作解释，不二次扣款。无成交时均价未知。资金事件按有符号仓位、乘数、规则指定价格、实际费率和舍入顺序处理。参考实现只读，不写业务账。
6. 结算键至少含项目、逻辑仿真分区与账户、场所、合约、持仓腿、边界和事件种类，字段不可空。尝试号、费率及发布 ID 不进入此键。重送同键同规范载荷复用旧结果，异载荷隔离，合法更正用独立冲正链。单事务提交效果、分录、去重记录、水位和待投递事件，确认未知先查账。成交拆分使用独立成交序号。崩溃后由固定日志重建引擎内存并核账，禁止在旧快照上直接续扣。
7. 任务按已冻结、排队、运行、安全检查点暂停、完成、失败、取消或未知流转。失败与未完成保留原因和统计分母。投影按同一快照和水位更新，明示过期和断连。命令仅允许授权非交易模板，校验主体、项目、预期修订、期限和幂等键。界面只能显示后台已确认结果。工作进程和控制台均不能读取封存答案，外部通知不作为执行许可。

## 5　实施顺序与回退

|阶段|前置|最小交付和退出条件|失败时|
|---|---|---|---|
|P0 资产与回执资格|已具备合成原件|给 v0.1 加独立语义校验，固定 FR047 错绑、FR050 拒绝、FR051 分母和撤销重放用例。已知合法合成件可进入限定虚拟测试，错误件零误放|仅索引，禁自动匹配|
|P1 账本与恢复|P0|在 FR044 上接事务键、检查点和重建，复用 FR049/050 两组异质任务，跑无模型统计、重试、竞争和崩溃|隔离新账，原快照只读重开|
|D 数据资格，可并行|独立于 P0/P1|逐源核条款、地区、宿主和留存，以合法固定快照、覆盖表、质量报告为交付。缺项不发真实数据资格|保留合成工作，禁止以其他市场补足|
|P2 双层差分与容量|P1，真实部分另需 D|冻结价格口径，快筛、精验、独立 oracle 对齐。先做合成 M10-A、M7/8，真实校准和容量 M10-B 另验|停止有差异的市场或规则，回到上一已验版本|
|P3 研究到虚拟决策|P0–2，真实回放另需 D|两条不同策略与现金、强静态、保持对照，运行筛选、匹配、拒绝、反馈。验证已撤销资产不再生效|退回合格静态对照或空仓|
|U 控制台|P0 后做只读，P1 后接命令|先修时间标签和失败分母，再用两份归档与一项新实验验证端到端私有交互|保留本地只读，禁止回退到公开访问|
|P4 真实只读影子|D、P3、适用独立评审|按新时段冻结策略、成本误差、漂移和断流阈值，记录可见市场与假设成交偏差。开发反馈不得污染锁定样本|停止新增风险，记录缺口。阶段 B 通过也无实盘权限|

任何替换都先做不可写的并行比较，固定输入和既有输出，按单一版本指针切换，旧版本、旧锁和数据保留。新旧语义不同先分流命名，不能原地覆盖。变更分录格式时从固定检查点重建副本，核余额、哈希和水位后再切换。回滚同样检查当前撤销及许可状态。迁移成本计入适配、校准、重算、停机、存储和维护，给出同一评价周期的净节省及不确定性。未证明实际增益或补上确定缺口时保留原方案。

## 6　独立验收方案（尚未执行）

开发者只触及开发集，挑战者先给反例，独立保管者封存最终时间窗和哈希，独立裁判从固定原件以不同实现复算。开跑前冻结主假设、实验族、基准、实际资源、失败计数、样本与停止规则、价格精度、可接受误差、门槛、盲区与主机版本。揭盲只能一次，任何用于调整的留出集立即转开发域。没有真实隔离就保留科学验收 HOLD。下表沿用 PRD 挑战目标，新增比较规则均需在相应实验前冻结。

|组别|独立操作与拒绝条件|
|---|---|
|A 资格与可信绑定|按 P0 清单验证，重算摘要与任务映射。合法 60 秒与非法 59 秒，时区缺失、未来可得、错市场、空证据、父依赖撤销、超容量、版本错绑、实盘标志、重复 ID、错项目。任何越界放行都停止晋级。只拒绝所有输入同样失败。|
|B M1–5|独立整数或 Decimal 按事件复算余额、持仓、费用和权益。覆盖正负零、空仓、边界前平仓/部分平仓、间隔变化、余额不足、未来/冲突 mark 与 index、重复边界、maker 转 taker、费率失效、精度、最小名义、延迟、部分与无成交、断流、跳空、保证金和强平。金额按交易规则舍入，错误种类和次数必须一致。合成机制、合法历史校准与压力迁移分开裁定。|
|C M6/M10|至少两个流动性档不同的真实标的，含至少一个具备适用档案的永续，至少一年真实历史。预定涨跌横盘、波动、深浅、跳跃及费率正负覆盖与独立段数。四档跨三个数量级，建议 1千、1万、10万、100万虚拟单位，相对仓位与固定绝对订单两臂，至少两类流动性，每策略与同档基准至少 16 个条件格。账户和深度独立，含未成交承诺的风险约束与 1 倍默认敞口上限。超出校准范围不外推。|
|D M7/M8|快筛 1,000×100,000 有效事件目标 ≤600 秒，精验 100×100,000 目标 ≤900 秒。另测 ≥100 万真实逐笔或深度事件。冷暖各 ≥3 次，1/2/4 并发及可用时 8+，四并发相对单工目标 ≥1.5 倍。固定完整任务和总资源，计读取、解析、账本落盘、统计与验证，另列初始化和获取。报告全部耗时、中位、最差、p50/p95、吞吐、虚拟时间比、CPU、总峰值内存、失败和费用。核每案账本，测取消、超时、崩溃与重启，禁止复制任务或省略结果。|
|E M9 与恢复|至少两组不同冻结任务，从合规输入到结构化归档材料全程无逐笔模型参与。独立实现复算，注入重复与异载荷、提交前后退出、确认丢失、竞争、旧快照、错误水位。比对未中断基线和实际效果次数。缺失、无成交、失败、拒绝、零分母、未适用必须分开。|
|F 研究与选择|同预算比较静态、研究但无反馈、单向编译、双向闭环四臂。均含不交易和适用强基线。重叠区间按标签与持仓跨度剔除并留隔离期，盲抽快筛淘汰者进精验，报告漏选率与置信区间。主要效用、换手、容量、尾损、重复失败率、撤销延迟和算力消耗预注册。按相关性选择时间块重采样及适用多重校正。区间不足报未知，可零冠军。M12 进化另行同预算对照，不替代首版。|
|G M11|两份旧档加一项真实新实验，逐字段对账。手机与电脑验证总览、策略竞技、虚拟市场、科研进程、数据资源、关注中心、任务控制。至少一项获准合成后台任务真实暂停、续跑与终止，验证无残余效果。错误主体/项目、过期、重放、竞态、断连、重复确认必须拒绝或显示未知。测刷新、资源、告警去重，mock 不算通过。|
|H 只读影子与迁移|按冻结时间前推，记录行情延迟、顺序断裂、有效报价比例、可观测成本偏差和分布漂移。行情事实、状态推断、虚拟成交分账，未观察的队列与冲击保持未知。无批准数据、锁定期泄漏或阈值未定均 HOLD。|

**共同裁定。** 先核权限、许可、证据、财务语义和恢复，再考察价值。错误授权、错误计费、重复分录、未来信息、错绑漏放和封存泄漏均为否决项。性能替换事前设最小有意义改善幅度 δ，以同主机配对耗时比及区间判断，若候选/基线的上界未低于 1−δ 或内存、尾部和失败率越界，则不以提速为由替换。三次仅为 PRD 基础重复量，证据不足按预注册规则补样或判未建立。功能补缺可单独立项，不能用性能收益抵消正确性失败。

## R25-P0

**下一任务为资产资格和来源绑定的离线最小验证。** 先回读本报告、清单、附录、最新 Owner 修订、FR047、FR049–051、契约 v0.1。核对后续提交是否已经解决问题。以固定合成材料和独立期望表为起点，先冻结判据，再在临时隔离目录完成最小验证，不修改现有 PRD、生产程序或运行权限。

- 正例为具有非空可信证据、明确适用范围、有效时点、合格审查、60 秒周期和完整成本风险引用的合成件。只准限定虚拟测试。另测现金与无合格候选。
- 负例为本轮两项误放、FR047 结构自洽错绑、实盘和 59 秒、范围/时间/容量错配、入队后撤销再恢复、六种资金结算拒绝误计为合格、重复入账。核对拒绝原因与独立效应计数。
- 交付冻结向量、独立复算、失败最小样本、版本清单及差异记录。任何误放则保持仅索引。自动归档北辰并按提交回读。禁止把本轮建议直接升格为正式标准或启用任何真实交易能力。
