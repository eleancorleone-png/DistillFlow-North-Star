# 北辰：两份灵感库的独立反证审阅（2026-12-24）

状态：RESEARCH REVIEW / 非 PRD / 非架构承诺 / 无新增实施或费用授权。由 Dot 小豆龙综合四个独立研究席（基础设施、认知与验证、资源与评价、跨域与应用）及自身审阅。各席实际回读两份文件并核对相同 blob SHA；分别查阅公开原始论文、规范或官方文档。覆盖原始库 57 个登记 ID、专题 27 个编号章节，相关历史补充一并考虑；不是逐一审计其中所有仓库、许可证、所有引用或复现论文。没有为本审查运行外部付费模型、安装部署、改动权限或产品代码。旧历史记录保持原样。

## 1. 审阅对象和原则

- [历史灵感库](https://github.com/eleancorleone-png/DistillFlow/blob/vision-archive/vision/inspiration-vault/DF-INSPIRATION-VAULT.md)，Git blob `bdd58d39f3b7205d103949f71b32f974eb6208ae`。
- [北辰专项灵感库](https://github.com/eleancorleone-png/DistillFlow/blob/vision-archive/vision/inspiration-vault/DF-IDEA-20261224-NORTH-STAR-RESOURCE-ORCHESTRATION.md)，Git blob `3b04405ffb38ba1c5729e044cf94bb03fa696856`。

本审查以模型实际使用效果为判断对象，不以题目数量、理论命名、工具数量、模型自述或论文结论替代实际增益。保持 North Star 工作约定，不迁移旧 PRD。所谓保留指工程思想或候选能力，不是已实现；合并指研究选题的去重，不是合并代码；休眠不是删除历史。

## 2. 我的战略结论

北辰不应先成为通用多智能体操作系统。它最适合成为模型可以随时招取能力、无需承担复杂基础设施管理、能够安全重新接续真实任务的薄型工作环境。技术路线从自然发生的需求向外生长，而不是按灵感库向内填充。

四项独立席的交集：
1. **可靠的工作连续性**：把任务的可恢复状态、证据与下一步外置。控制面（判断、权限）和执行面（工具、程序）分开；通知只负责提示，不充当工作真实状态。
2. **按需工具和知识**：原生工具、Agent Skills、MCP 和成熟解释器优先；检索或推荐不足时必须能回到完整来源。没有必要预先构建通用路由平台、动态工具生命周期系统。
3. **把重复认知转成经过验证的能力**：只固化问题中确定且稳定的部分，包括输入域、有效版本、前置条件、反例和回退。模型处理开放判断。
4. **动态分配和自我约束**：能用程序就不占模型资源；单主体能解决就不分派；可独立并行才合理使用子席；复杂、高风险难题可直接用高能力判断。以全部合格产出成本为比较基础，不默认便宜模型先试。

最大反方：原生工具和简单脚本可能已足够。若新增外骨骼不能提高实际完成质量或降低时间、返工和操作摩擦，其维护成本本身就是充分的停止理由。北辰可以变薄，甚至某类能力完全让位于成熟替代方案。

## 3. 历史 57 项逐组处置（全部 ID）

缩写 1216 / 1217 / 1218 / 1222 / 1223 / 1224 均指 2026 年 12 月的对应日期；如 1218-005 指 DF-IDEA-20261218-005。下表分组互斥，共 57 项。

| 组（数量） | 原始 ID | 判断及实际含义 |
|---|---|---|
| 直接采用为实践（8） | 1216-001；1218-001、003、008、009、037、044；1223-001 | 求真、成熟技术优先、证据资格、契约测试、技术检索、真任务复用、复杂度代谢、宿主无关资产；这些首先是工作方法，不建设同名系统。 |
| 有自然需求时的环境与上下文（7） | 1217-001；1218-005、023、024、025、042；1224-001 | 合并为按需工具/知识、可恢复执行、必要交接。实际平台所支持的入口优先，不声称内部注意力控制、任意数据无损、自动热注入或无限权限。 |
| 合并为可验证求解与程序化（8） | 1218-031、032、033、034、035、036、045；1222-001 | FGAO、PCS、UGCD、AIF、CNIA、FGDAE、CID、AMCIA 不另设八个平台：已定义的目标与约束才交给现成求解器或可复用脚本；验证范围外保留 UNKNOWN；自动数学化远期。 |
| 资源动态分配（3） | 1217-002；1218-038；1222-003 | 以真实任务类别、风险、资源与验证代价选择程序、当前模型或可用子席；先规则、后实测；不预建模型画像/自训练路由，不强制逐级上升。 |
| 评价及增益假设（7） | 1218-002、022、026、027、028、029、030 | 合并为相对客观且风险适配的评价。保留固定基线、反例与成本；不建设固定仪表盘/公开评测实验室来证明潜能比例、通用规模律或复利。 |
| 机会与未来产品（7） | 1218-004、006、007、039、040、041；1222-002 | 灵感关联、机会发现、经济再投资、文学、跨媒介作为未来真实应用候选；以自然需要检索与评价，取消独立情报部门/商业机器的建设义务。变现须真实质量、合法市场和回款证据。 |
| 旧阶段路线（1） | 1218-043 | 历史 V1.5 双轨阶段规划不迁入北辰；其中确定化、接续、真实匹配对照并入上述思路，V1.5 历史限定通过及 G2 HOLD 保留旧结论。 |
| 休眠或拒绝字面工程化（16） | 1216-002；1218-010—021、046—048 | 哲学角色辩证、数字生态、冻结权重持续成长、智能社会、发育、训练、虚拟教育、文明、微型集群、人工大脑（含 OACE），外置理解、数学理解、认知动力学。只提取可具体测的独立探索、角色隔离、反馈与跨域迁移方法。拒绝把有机体、人格、内驱、神经元/参数类比或无限增长当作工程证据；未证明并不等于已经证伪。 |

专题 27 章同样归并：§1/5/12/14–15 归入成熟能力选择；§2/10–11 归入接续与隔离；§3–4/16–17 归入资源选择与评价；§6/19/26–27 归入上下文与证据；§18/20–22 归入程序化复用与净收益；§7/9/13 作为边界、路线判断及反方记录；§8/23–25 归入未来真实应用。每组均可随实际使用改变，不另设功能验收清单。

## 4. 核心证据、替代及反证

### 基础设施和接续

- [官方 Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels) 解决私有服务接入，不提供持续在线、无限权限或模型接续的保证。[MCP Events](https://developers.openai.com/plugins/build/mcp-events) 明确在符合条件的 Dot 中支持事件订阅；需要持久订阅状态、认证、HTTPS 回调。2xx 表示接收，不表示实际任务完成；事件可能重复/乱序，需幂等、重查状态、过期和撤销。工具变化需复扫，不默认热更新。故优先用现有通道，只有自然的异步任务需要时试事件；不先建 Watchdog。
- [MCP Tools 规范](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) 的工具发现与变化通知依赖宿主能力协商；注解不能替代授权。[Agent Skills 规范](https://agentskills.io/specification) 已提供渐进读取、脚本和资源结构。直接继承这些，不重造注册表或技能生命周期。
- [Temporal Workflow Execution](https://docs.temporal.io/workflow-execution) 的持久执行、回放与模型决策记忆不是同一概念。简单任务优先现有执行器、GitHub Actions、SQLite 和持久检查点；仅多服务长依赖反复出错才考虑成熟调度。
- 北辰已有[原生独立 MCP 读取](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/e1cca5b62801224c9dae3a0a93ab0b548776994f/research/mcp-tunnel-independent-server-native-read.md)、[跨进程固定审计重开](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/80fb3a4e74726771ae20bdc494485d5b6e740447/research/local-mcp-one-audit-job-reopen.json)、[公开记录持久检查点恢复](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/c5ec5d51f15b8306cf28f19a887fd66832abe515/research/public-mcp-library-checkpoint-recovery.md) 限定实证。[普通账户持久卷试验 HOLD](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/97e4ae4b8fd989c6b952ed6f8495cdde34f82f80/research/railway-nonroot-volume-pilot-hold.md) 保留。不能推断原机长期运行、真正跨宿主恢复、付费权益和父模型自主接续已通过。

### 认知资产、知识与求解

- [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/) 说明长度和位置会影响信息提取。[Sufficient Context](https://arxiv.org/abs/2411.06037) 区分缺信息与接收模型能力不足；有充分信息也可能答错。[LLMLingua](https://arxiv.org/abs/2310.05736) 属实证压缩，不是普遍无损。优先原件、版本、约束、反例的按需检索，拒绝把字节减小等同增益。
- [ToolRet](https://aclanthology.org/2025.findings-acl.1258/) 的工具检索任务提示：被检索的工具集合可能不完整。动态推荐必须保留完整搜索和回退，而不是仅测工具描述长度；[Anthropic Advanced Tool Use](https://www.anthropic.com/research/advanced-tool-use) 已实现延迟工具查找、程序调用、用例供给等候选能力。宿主原生支持与北辰实测分开。
- [ExpeL](https://arxiv.org/abs/2308.10144) 和 [Agent Workflow Memory](https://proceedings.mlr.press/v267/wang25bx.html) 支持在特定任务中从轨迹抽取经验；AWM 自身的组合反例提醒经验并非总能叠加。[ACE](https://arxiv.org/abs/2510.04618) 讨论上下文塌缩和增量演化。仅将经验证的重复经验固化，不把错误反思变成强制规则；[无外部反馈自纠研究](https://proceedings.iclr.cc/paper_files/paper/2024/hash/8b4add8b0aa8749d80a34ca5d941c355-Abstract-Conference.html) 提示反思可能损害推理。
- [PAL](https://proceedings.mlr.press/v202/gao23f.html) 证明适用任务可以交给程序解释器；[Z3](https://microsoft.github.io/z3guide/docs/logic/intro/) 证明编码约束而非自然语言真实含义；[Hypothesis](https://hypothesis.readthedocs.io/en/latest/tutorial/replaying-failures.html) 支持属性测试、复现反例。定量可判定部分直接调用，先不建通用测试生成器或认知编译器。[CEGAR](https://www.cs.cmu.edu/~modelcheck/onr/pubs/abstraction03clarke.pdf) 可作为反例修正启发，但严格性质不自动迁移自然语言。
- [FunSearch](https://www.nature.com/articles/s41586-023-06924-6) 是可靠程序评价域内的科学搜索成功；不能外推任意开放科研。具有严格求解和反例的局部机制才应优先复用。

### 异构调度、评价和净收益

- [RouteLLM](https://github.com/lm-sys/RouteLLM)、[FrugalGPT](https://arxiv.org/abs/2305.05176) 已研究成本质量路由；路由对工具长任务的有效性仍需实证，不从头建模型画像或训练路由器。现有 [Inspect AI](https://inspect.aisi.org.uk/) 足以作为正式评估候选，普通任务用明确断言和有必要的独立审查，评价也要计成本。
- [Scaling Agent Systems](https://arxiv.org/abs/2512.08296) 报告多代理效果依任务结构而变：可并行与强顺序任务可能方向相反。[MAST](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b1041e52d3be19f0a9bc491657488e4a-Abstract-Datasets_and_Benchmarks_Track.html) 总结设计、跨代理一致性和验证失误；[LLM-as-a-Judge](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91f18a1287b398d378ef22505bf41832-Abstract-Datasets_and_Benchmarks.html) 记录位置、篇幅、自偏好等。评价不等于多数投票；先可执行判据，再合理盲审、交换顺序、抽查误放/误拒；复杂开放任务允许 UNKNOWN。
- 低价级联必须比较低价执行＋验证＋升级概率×高级资源＋返工协调＋维护摊销与直接高能力方案，在同等质量约束下比较。正确候选存在的概率不是实际选中正确候选的概率，相关错误会破坏独立抽样假设。
- 免费资源限制按实际账户与服务条款核实，不能把免费模型列表相加为实际额度。[OpenRouter 限额](https://openrouter.ai/docs/api_reference/limits)、[Groq 限额](https://console.groq.com/docs/rate-limits)、[Google AI Studio 限额](https://aistudio.google.com/docs/rate-limits)与[条款](https://aistudio.google.com/docs/terms)、[Cloudflare Workers AI 价格](https://developers.cloudflare.com/workers-ai/platform/pricing/) 均有不同共享约束或使用条件。[LiteLLM](https://docs.litellm.ai/docs/proxy/ai_tool_budgets) 的预算机制也不能作为唯一硬保护。未查询本项目账号权益，未申请登录，未调用 API；429 等合法恢复，不绕限制，不默认付费回退。
- [METR 2025 真实开发者实验](https://metr.org/Early_2025_AI_Experienced_OS_Devs_Study-paper.pdf) 观察到真实工作与主观提速之间可以相反；[2026 续研更新](https://metr.org/blog/2026-02-24-uplift-update/) 指出样本和测量设计变化。不是当前 Dot 的生产力结论，但恰好否定用自感、轮数或单纯规模推断净增益的做法。[Anthropic 的工程实践](https://www.anthropic.com/research/building-effective-agents) 也建议简单可组合方案先于复杂抽象。

### 跨域与商业

- [Re3](https://aclanthology.org/2022.emnlp-main.296/) 支持有限长度故事的分层故事计划、状态回注、选择与编辑；不是中文长篇或盈利证明。[Doshi 与 Hauser 的随机实验](https://pmc.ncbi.nlm.nih.gov/articles/PMC11244532/) 显示 AI 创意帮助可能提升单篇评价却降低总体多样性。创意抽样不是工程上完全可判定的正确性，也不自动产生销售收入。
- 金融实验室的合成账本、费用结算可程序核验，过去收益不能证明未来市场盈利；文学人物状态和技术格式部分可程序化，审美及市场反应需独立真实反馈。先保留领域差异，只迁移可明确验证的子性质，不整套照搬软件工程流程。
- 商业再投是条件选择，不是北辰的工作指标。不能将免费调用、创意样本量、发布数量或想象中的收入当作真实单位经济性；无自然应用时不创建市场数据采集、批量创作、账号或发布任务。

## 5. 独立提出的三个改进方向（候选，非实施）

**A. 恢复前先对账（work continuity by reconciliation）。** 现在最有实际吸引力：持久状态仅记目标、准确输入版本、作业 ID/尝试、真正终态及证据、下一项实质动作。事件是唤醒提示，结果记录为真源。下一次自然异步任务才实际试从新会话读取终态、核验并完成下一动作；重复或乱序回执不重复提交，不用事件投递或状态消息假装接续。若程序已能提供足够可靠的结果，停止增建编排。反例：北辰[真实审计证据](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/55d211537060cbeb5ebc06fbf22889afd906e5e8/research/osv-scanner-fixed-job-observation.md) 曾在网络失败与成功中得到同样的 JSON bytes，必须将退出状态、覆盖度和内容验证结合。

**B. 知识不是指令。** 分清三类：经授权的规范、绑定来源/版本的观察证据、具适用域/回退的可选技能。失败案例可成为测试，不自动变成全局政策。真实重复摩擦才开发程序脚本，保留未知与原件。避免把知识规模或上下文压缩强加给每个模型。

**C. 把“更好用”测在工作边界。** 比较直接使用成熟原生工具与单项增强；评价任务实际正确性、总墙钟时间、可计量成本、返工和人工分钟，缺失记 UNKNOWN。必要时冻结任务及质量判据、留出未见工作，避免事后挑样。对重复工作可记录是否真正省掉一次用户催促、一次重读、一轮重复启动或一次独立返工，不以模型自报舒服或单轮 PASS 代替。合格任务一次对照只是一条观察，不足以通过原 G2 或宣布通用智能增益。

以上研究方向仅在真实需要时自然进入工作，不新建总系统、固定代理编制或全功能路线。新增依赖前比较原生方案及更简单替代；没有可见边际收益便停止，不因理论优美继续投入。

## 6. 当前结论

选择性吸纳，原机及成熟宿主仍为合理候选但需实际验证。保留局部可用成果和明确失败，先把已有工作做得更顺手，再从真实摩擦长出能力。没有任何灵感因本次审阅自动获准进入实现。科研归档不构成实际运行、通用增益或正式验收。
