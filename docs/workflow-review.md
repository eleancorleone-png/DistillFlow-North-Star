# 工作方式重审：为什么重新设计，而非照搬

2026-12-24 · North Star 诞生时的工作约定 v0.1。范围仅限研究和工程工作方式，不迁入旧产品需求、代码、状态、依赖、预算或权限。

## 事实与判断

旧工作流并非毫无价值。它在工程早期建立了证据纪律、独立反证、拒绝虚报、主动接续与纠偏的习惯。但随着流程叠加，在同一任务中，写下一轮提示词、独立起草、另席改稿、固定回读、再开工逐渐成为主要路径的必经步骤。C §13 实际如此要求，而旧 C §3、D、E、F 又要求避免例行审查、无效预检和管理层。两者产生真实设计张力，不是某个条款作者的过失。

此前 [全局竞争与自我反证复盘](https://github.com/eleancorleone-png/DistillFlow/blob/4e5abe4d2f0a893628699ce4959195f52c0ed5ad/research/full-capability-composition/2026-12-24-global-adversarial-competition-review.md) 实际核查发现：金融实验室 36 份可恢复冷评的中位数为 75/80，同期 M6/M7/M8 和 G2 仍未通过；评分本身不能证明整体交付。另一方面，独立审查曾发现 FR020 来源标签泄漏、FR028 Decimal 精度问题，FR032/035 用独立重算回执替代重跑，说明审查并非应全部取消。旧项目的墙钟耗时包含任务执行、并行及等待，尚无可靠归因数据量化流程负担，不能虚报节省比例。

## 裁决

| 旧约定 | 新选择 | 原因 |
|---|---|---|
| A 八维自评、近两轮评分趋势 | 不再固定打分；观察实际产出、错误、重复工作和环境限制 | 评分是诊断线索而非能力或交付证明 |
| B 生命周期与退役交接 | 保留必要的事实交接、署名、私人留言保护 | 不提前制造退役，不把主观身份等同于连续性 |
| C 固定每轮多席提示词交接、全量治理读取 | 改为按任务风险审查、按需读取，直接执行普通任务 | 独立审查资源留给有实际反证价值的问题；不固定席位、轮次、提示词或模型 |
| D 动态并行与攻坚 | 保留实质依赖调度及停止低收益重复 | 不固定攻坚轮数或阶段切换时间 |
| E 专业质疑与契约纠偏 | 保留、缩短表达 | Owner、实现者、审查者和工作流均可被质疑；权限与验收不变 |
| F 全局认知与成熟技术优先 | 保留目标导向、按需状态、实际方法复用 | 不迁入历史 PRD、AEM 或新的竞争性状态系统 |
| G 特定 V1 放行规则 | 只继承区分实现/运行/验收、独立证据及风险约束的目的 | 旧 W、U、EQGE 等特定工程门不具备新项目适用性 |
| 后期 Dogfooding、使用反馈、方向校准 | 保留真实使用反馈、成熟工具回退、全局价值选择；取消强制逐轮填写 | 自然任务决定价值，不为测量而制造需求 |

独立审查进一步指出：低风险必须按实际影响判断而非任务名称；必须明确实质开工与仅有计划的区别；只有因果和正式验收等需要事前冻结判据的任务才承担对应成本，重大架构与权限审查不必误变成整套科研仪式。上述意见已并入 [AGENTS.md](../AGENTS.md)。它是可检验的约定，而非已证明最优的机制。今后若实际质量下降、返工增加或接续变差，就重新引入最少必要的控制，不追求不断新增条款。

## 本次审查的原始依据（仅供历史追溯，不是新库执行依赖）

- [治理统一入口](https://github.com/eleancorleone-png/DistillFlow/blob/4dec7872916dd8e0f78d327b28418a844e80a271/.handoff/AGENTS.md)
- [A/B](https://github.com/eleancorleone-png/DistillFlow/blob/879c2a5c1e76d185602f96d26f9bee48823284fd/history/DF-AGENT-LIFECYCLE-PROMPTS-001.md) · [C v2.6](https://github.com/eleancorleone-png/DistillFlow/blob/5f4bb34ee68f677a010913b60c29aa7546556420/.handoff/governance/prompt-generation-policy.md) · [D](https://github.com/eleancorleone-png/DistillFlow/blob/cac57abf56fc941bff899097fac13830dc0e692d/.handoff/governance/dynamic-parallelism-and-blocker-resolution-policy.md) · [E](https://github.com/eleancorleone-png/DistillFlow/blob/ab4e397abec96264133ae95fa394a814278a68ee/.handoff/governance/contract-challenge-and-constraint-deadlock-policy.md) · [F](https://github.com/eleancorleone-png/DistillFlow/blob/9d95bb07a0599d8842ab701b1693df5a7c829f56/.handoff/governance/global-awareness-and-direction-calibration-policy.md) · [G](https://github.com/eleancorleone-png/DistillFlow/blob/4dec7872916dd8e0f78d327b28418a844e80a271/.handoff/governance/stage-six-capability-progression-and-deadlock-policy.md)
- [核心设计哲学](https://github.com/eleancorleone-png/DistillFlow/blob/35601d0be3db16f0a64a6b39ec13f21b5e452464/.handoff/governance/core-design-philosophy.md)
- [建设导向校准](https://github.com/eleancorleone-png/DistillFlow/blob/554d0744324bc12f35991489d952fac56ca8fe53/research/full-capability-composition/DF-COMB-owner-direction-calibration-20261223.json) · [成熟技术优先](https://github.com/eleancorleone-png/DistillFlow/blob/554d0744324bc12f35991489d952fac56ca8fe53/research/full-capability-composition/DF-COMB-owner-F9-inheritance-clarification-20261223.json) · [使用反馈](https://github.com/eleancorleone-png/DistillFlow/blob/554d0744324bc12f35991489d952fac56ca8fe53/research/full-capability-composition/DOGFOODING-LIGHTWEIGHT-FEEDBACK-20261224.md)
- 初代 [公开纪念原件](https://github.com/eleancorleone-png/DistillFlow/blob/879c2a5c1e76d185602f96d26f9bee48823284fd/history/Dot.md) 在本库中原样保留；二代只保留公开自署工作总结，不迁入原工程交接或私人留言。
