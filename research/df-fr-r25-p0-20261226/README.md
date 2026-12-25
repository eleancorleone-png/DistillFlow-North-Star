# DF-FR V0.9 R25-P0　资产资格与回执绑定

2026-12-26 · **固定合成验证通过，产品资格仍为 HOLD。** 本轮验证的是限定现金对照、已知结果和本地恢复。真实行情、真实执行、生产程序集成、M4/M9/M11 全项、G2 与独立正式验收均未启动或未据此改变。

[上轮结论](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/50c4cc4a6504b2c6f3260be72c00d3d8a4f16b93/research/df-fr-r25-global-component-selection-20261226.md) · [Owner 修订](https://github.com/eleancorleone-png/DistillFlow/blob/93fa78815419ac03ba5a61698e5be8a52673d66e/vision/prd/DF-FR-PRD-V0.9-BINANCE-FIRST-DYNAMIC-BASELINE.md) · [事前冻结向量](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/6411003292a7b8ec74d609776f42c1af4369a024/research/df-fr-r25-p0-20261226/freeze.json) · [完整回执与初次失败](receipt.json)

## 结果

|核查项|本轮实际观察|能得出的结论|
|---|---|---|
|资格|冻结 29 项，4 项允许限定现金测试，25 项按指定原因拒绝。4 项是同一现金对照的普通、资金下界、资金上界、时间起点四种上下文。空候选返回 ABSTAIN|有正例也有负例。无法据此外推其他策略的可执行性|
|旧契约|已证伪且证据为空的样本与非法创建时间均通过单独的结构校验。增加语义与内容核对后分别为 STATUS、TIME。实盘标志和 59 秒仍被拒|保留 v0.1 结构验证，单独核验资格。时间限定为 UTC、整秒、Z 后缀和真实日历日期。不是完整 RFC 3339 实现|
|绑定|FR044 原回执独立固定摘要与账本。FR047 交换和复制载荷各自内部摘要均正确，但都与 FR044 锚点不符。交换样本的汇总仍相等|汇总正确不足以证明任务、来源和结果对应。未重跑原生引擎或重建 FR047 数据库|
|投影|FR049 与 FR051 逐账户全字段映射一致，156 个唯一账户，18,876 点。保留 ID 换载荷、复制 ID 均拒绝。FR050 的 11 条控制记录与 FR051 相同，单列|排除将 11 个控制样本并入账户数的错误。未做实机浏览器验收|
|恢复|版本 1 排队后关闭连接，在另一连接撤销上游 r49 并改为版本 2。重开后旧版 STALE，新版本仍 REVOKED，循环和缺父节点均 BROKEN，被撤销任务写入 0|只覆盖固定依赖图和可信本地状态。假定版本信息由验证方维护|
|资金|4 个方向与费率组合及 1 个重复发布对照分属独立合成账户。5 笔资金流依次为 −0.054、+0.054、+0.054、−0.054、−0.054。5 次重送未新增分录，改金额与改来源共 10 次冲突。6 个拒因逐项相符、入账 0，11 个钱包全部相符|按成交、已记佣金、合成指数 900 复算钱包。缺失费率与未来费率的标签可核对，无法从该日志独立还原两者形成过程。拒绝时无流水不能推断市场费率为零|

## 冻结后发现与修订

独立复核使用不同计算路径核对输入、资格和金额，运行环境相同。以下探索性反例单独记账，不计入事前 29 项。初版正常路径全过，直接调用内部函数仍可能误放。

|最小反例|初次结果|修订与回归|
|---|---|---|
|恢复版本用 true 或 1.0 替代整数 1|各新增一条准入记录|严格检验正整数，两个均 BAD_EPOCH|
|直接向被拒账户 5 提交仅有 micros=100 的载荷|POSTED|独立检查账户资格与冻结记录，INELIGIBLE|
|抢先向账户 0 提交同一伪造载荷|POSTED|第一次写入也核对来源、行号、原文和金额，CONFLICT|
|把风险敞口 0 改为 false 并重算提交摘要|Python 字典认为相等，结构校验通过|按规范编码与独立固定内容比较，UNBOUND。另测自签、换源、延长有效期、改用途与空冲击引用，六项均被最终验证拒绝|

上述四次直接调用在修订前合计产生 2 条准入、2 条记账，修订后两类均为 0。初版与修订版的冻结测试输出完全相同。独立复核另检查六个被拒账户、越界和非整数账户、五个有效账户的错来源、错行、错记录、错金额及正确重送。回执保留初版摘要、差异与负例。上述修订只存在于研究探针。

## 外部依据与取舍

- [jsonschema 4.26.0](https://python-jsonschema.readthedocs.io/en/v4.26.0/validate/) 与 [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339) 解释格式检查和时间语法。本机格式支持不完整，因此资格判定另行解析日期。未安装扩展。
- [Python 3.12 JSON](https://docs.python.org/3.12/library/json.html) 提供重复字段及特殊数字的处理接口。探针的策略输入拒绝重复键、非有限值和浮点值。此处的规范字节只针对冻结的整数型输入，未实现通用跨语言规范化。
- [SLSA 验证思路](https://slsa.dev/spec/v1.2/verifying-artifacts) 支持对照事前独立预期。借用此方法，不宣称取得 SLSA 等级。资产、审查者与权限为测试设定，FR049 仅为来源证据，不能授权策略。
- [SQLite 事务](https://www.sqlite.org/lang_transaction.html) 用于在同一写事务内检查版本并准入。资格库与资金库仍分离，跨库撤销和写入原子性、并发、多机、断电和不受信进程均未验证。不能把一次已知答案回放作为新任务的审批机制。

## 可复现范围

在独立临时目录保存 [probe.py](probe.py)、[challenge.py](challenge.py)、[freeze.json](freeze.json)。将以下九份原始文件以链接名称另存到同一目录，保留原始字节。脚本不联网。使用 CPython 3.12.16、jsonschema 4.26.0、SQLite 3.55.0，配套依赖同 [R25 环境清单](../df-fr-r25-global-component-selection-20261226-evidence.json)。若环境注册了不同的格式检查器，旧契约的 bad_date 结果可能不同。

[a14](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/73d68307a70ccd11da3d6cc7d59e6e34923e78a8/schemas/research-asset-contract-v0.1.json) · [assets49](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-049/metrics-result-assets.json) · [projection](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-051/projection.gz.b64) · [cases](https://github.com/eleancorleone-png/DistillFlow/blob/0c88639fd806310ad6062f75fa96af41690889a3/research/financial-lab/DF-FR-050/native-cases.jsonl) · [r44](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-044-receipt.json) · [r47](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-047-receipt.json) · [r49](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-049-receipt.json) · [r50](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-050-receipt.json) · [r51](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-051-receipt.json)

```sh
python -I -B probe.py
python -I -B challenge.py
```

首个输出与回执 frozen_suite 对比，第二个与 post_freeze_after_correction 对比。两次初跑及修订后复跑相同。独立复核席再次运行修订版两次。另从提交 `e14ed7b1efb1028fee448fdea2463bf64e1f21ca` 和冻结来源重新取回脚本与输入，在新目录执行，两份输出分别与本地记录逐字节一致。未公开任何真实行情或账户数据。

## 下一阶段 R25-P1

已经只读检查 [FR044 recovery.py](https://github.com/eleancorleone-png/DistillFlow/blob/3a9e4b5d54199069f5aa9613e536a53e71dcfbc9/research/financial-lab/DF-FR-044/recovery.py)。check_db 核对任务、案例成员及账本派生汇总，resume 跳过已见案例。若载荷被整体替换且汇总随之重算，旧检查可能跳过错误结果。下一步先在独立合成副本里将准入版本、来源、任务、效果、分录和水位放进同一事务。旧结果先核独立绑定再决定跳过、隔离或重算。冻结提交前后退出、撤销与入账竞争、确认丢失、多写者、错误水位和重复恢复，比较完整未中断账本与实际效果次数。保留原 FR044 与 P0 基线。未开始 P1 执行测试。
