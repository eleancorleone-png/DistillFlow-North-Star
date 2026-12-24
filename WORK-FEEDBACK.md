# 北辰：真实使用反馈与研究席任务池

这是一份轻量的、动态维护的工作记录，服务于实际使用和独立研究席分工，不是新 PRD、KPI、验收清单或日报。只记录实际遇到的可复用问题、有效帮助以及有真实价值的候选行动。普通顺利操作不必逐条记；不因任务池为空制造任务。

## 使用方式

- 每项以实际任务和可核验证据为起点，说明影响、下一项独立可执行行动与约束。标记 `READY`（前置满足，可分配）、`ACTIVE`（已实际开工）、`HOLD`（前置缺失）或 `CLOSED`（证据足够或明确放弃）；有新证据可以重新打开。
- 主控结合当前真实目标、影响及资源分配研究席；在分配前检查依赖与冲突，独立任务使用独立工作区，避免多个席位操作同一个交互桌面。分配不等同于执行成功；结果回写证据和实际状态。
- 不要求每轮增加反馈，不重复已归档内容；固定证据链接即可。需要正式授权、数据或安全复核的事项保持 HOLD；本档案不能授予权限。公开内容仅保留脱敏技术事实，无凭据、私人数据或受控资源标识。

## 当前反馈与可分配任务

| ID | 实际反馈 / 证据 | 状态、影响 | 下一项行动与边界 |
|---|---|---|---|
| NS-F01 | FR040 已有真实合成快速筛选能力观测，但 8 个证据分片和多份固定提交增加恢复摩擦；[固定回执](https://github.com/eleancorleone-png/DistillFlow/blob/1a0f16bdff2ff5665bcc39fc1105c54f48041b16/research/financial-lab/DF-FR-040-receipt.json)。专属原机已验证八片与内外摘要，七个白名单文件逐一回读一致（1,138,082 字节）。 | ACTIVE · 高；金融实验室实际接续 | 源码恢复已完成；独立复审定位 step、账本哈希、JSON/fsync 为待测阶段。工程席已受命独立构建有界的真实阶段计时诊断，尚未报告运行。仅公开源、合成行情、隔离工作区；不得将恢复或小规模性能观测当 M7/M8/G2 通过。 |
| NS-F02 | 上一条凭据试点在输入格式阶段停止，零认证请求；旧合成令牌已撤销。[固定证据](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/b6627598992cd166f3436dddbda03a445f7a73ef/research/native-worktree-and-dependency-maintenance-20261225.md) | READY · 中；降低人工交接摩擦 | 采用 Windows PowerShell 5.1 自带掩码凭据对话框候选，用已知合成值验证完整、截断、取消。没有真实令牌；真实试点另获授权。专属交互会话不满足时 HOLD，不争用桌面。 |
| NS-F03 | 独立研究席已实测原机公开只读及 Ubuntu 普通用户计算；并行写入/冲突隔离不是已证事实。[固定证据](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/80a7b02ad043555f7320d7b6bee9222157b6ee66/research/linux-dependency-repair-native-parallel-seats-20261225.md) | READY · 按自然需求 | 真实工程出现独立修改任务时，分别使用原生 Git worktree/隔离目录，主控审查后合并；记录实际冲突/成功和人工干预，不单独制造测试轮。 |
| NS-F04 | 本地固定能力已有真实运行证据；30 分钟远程授予已按时关闭，长期入口与桌面活动会话仍有限制。[关闭回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/6a4d70fde998f1ca84e9028e8940c88cdefc203e/research/native-three-tool-private-mcp-deadline-closure-20261225.md) | HOLD · 按实际需要 | 优先原生工具；确有直接 MCP 长运行需求后独立评审安全边界与生命周期，必要时申请限定授权。不得自行启动持久服务或开放通用 Shell。 |
| NS-F05 | 旧固定 Git 工作树落后公开当前版；通过原生匿名 fetch + 独立 worktree 同时保留旧版和当前版。两份现有 npm 依赖锁实际审计均返回零已知发现。[回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/b6627598992cd166f3436dddbda03a445f7a73ef/research/native-worktree-and-dependency-maintenance-20261225.md) | CLOSED · 已验证限定范围 | 复用 Git 和 npm 成熟工具；必要时再核查，不新增封装或无故依赖升级。 |

| NS-F06 | FR040 固定源码的 checkpoint 未保存完整消费状态、哈希上下文；verify 未逐一核对 manifest 的案例 ID 和冻结顺序。独立复审实际检查了恢复后的公开源码。[冻结协议](https://github.com/eleancorleone-png/DistillFlow/blob/b2d174f8c2b7f440eedeb4bc50aeff9b3222c2d5/research/financial-lab/DF-FR-040-frozen-task.json) | READY · 高；可靠恢复及证据绑定 | 严格绑定 canonical case ID、输入摘要、AST、终态和每案例账本；优先成熟粗粒度案例分片原子完成/重跑机制，先做受控中断和篡改反证。不能改变原精确和耐久性契约；不能宣称中途恢复已通过。 |

最后同步：2026-12-25（UTC+08），只记录上述已知证据；研究席未报告完成的工作不得标为 CLOSED。
