# 北辰：真实使用反馈与研究席任务池

这是一份轻量的、动态维护的工作记录，服务于实际使用和独立研究席分工，不是新 PRD、KPI、验收清单或日报。只记录实际遇到的可复用问题、有效帮助以及有真实价值的候选行动。普通顺利操作不必逐条记；不因任务池为空制造任务。

## 使用方式

- 每项以实际任务和可核验证据为起点，说明影响、下一项独立可执行行动与约束。标记 `READY`（前置满足，可分配）、`ACTIVE`（已实际开工）、`HOLD`（前置缺失）或 `CLOSED`（证据足够或明确放弃）；有新证据可以重新打开。
- 主控结合当前真实目标、影响及资源分配研究席；在分配前检查依赖与冲突，独立任务使用独立工作区，避免多个席位操作同一个交互桌面。分配不等同于执行成功；结果回写证据和实际状态。
- 不要求每轮增加反馈，不重复已归档内容；固定证据链接即可。需要正式授权、数据或安全复核的事项保持 HOLD；本档案不能授予权限。公开内容仅保留脱敏技术事实，无凭据、私人数据或受控资源标识。

## 四条长期并行研究线

依据 [两份灵感库独立反证审阅 §2](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/e9a684483c25758c6ae75ef08414c2cdba70b8a9/research/inspiration-vault-independent-review-20261224.md) 所归并的四项能力。它们是方向，不是预设模块或必须持续派工的职责；以真实任务产生的摩擦启动研究、实验、复审，再决定继承、改进或放弃。

| 方向 | 当前实际切入点 | 何种证据才算进展 |
|---|---|---|
| 可靠接续 | NS-F01 / F06 / F07：恢复固定 FR040 资产、任务状态和精确验证；异步作业有自然需要时再研究官方 Events 等成熟机制。 | 新席能依据固定输入和实际终态完成下一实质动作；重复或故障不导致错误提交；不把回执、触发或归档等同于接续。 |
| 按需供给知识与工具 | NS-F01 / F05：任务直接定位固定研究证据并使用现成 Git 和工具；NS-F02：实际需要时安全准备凭据入口。 | 真实任务正确找到适用来源/版本、操作边界和合用工具；保留完整来源及回退，实际减少检索或操作摩擦。 |
| 重复认知程序化 | NS-F06 / F08：程序核验冻结案例、账本计数及结果结构；当前 FR040 性能诊断分解确定性计算。 | 在原任务接口按精确契约成功，独立反例拒绝、可复现；实际避免模型手算/重复判断，不扩大已验证域。 |
| 动态分配智能资源 | NS-F03：主控、独立评审与工程席按真实依赖分工；FR040 性能和验证问题可独立并行。 | 记录合格产出、实际总成本/时间、协调、失败与人工干预；没有可比基线不声称并行或增益更优。 |

## 当前反馈与可分配任务

| ID | 实际反馈 / 证据 | 状态、影响 | 下一项行动与边界 |
|---|---|---|---|
| NS-F01 | FR040 八片、内外摘要、七个原件真实恢复，独立席完成原生隔离的阶段性能诊断。[FR043 固定回执](https://github.com/eleancorleone-png/DistillFlow/blob/2783ec326294a56185cc126b31bc3de2e10750b0/research/financial-lab/DF-FR-043-receipt.json) | CLOSED · 限定通过 | 160个合成案例×10000有效分钟三次结果完全一致；修正计时偏差后中位 1.279 秒，step/counter 约64%。不构成加速或 M7/M8/G2 验收。后续优化见 F08。 |
| NS-F02 | 上一条凭据试点在输入格式阶段停止，零认证请求；旧合成令牌已撤销。[固定证据](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/b6627598992cd166f3436dddbda03a445f7a73ef/research/native-worktree-and-dependency-maintenance-20261225.md) | HOLD · 原机离线；降低人工交接摩擦 | 采用 Windows PowerShell 5.1 自带掩码凭据对话框候选，用已知合成值验证完整、截断、取消。没有真实令牌；真实试点另获授权。专属交互会话不满足时 HOLD，不争用桌面。 |
| NS-F03 | 独立研究席此前实测原机只读及 Ubuntu 计算；本轮两个工程席在不同目录真实执行性能诊断与结构验证，安全共享已安装解释器只读，主控复核。[FR043 固定回执](https://github.com/eleancorleone-png/DistillFlow/blob/2783ec326294a56185cc126b31bc3de2e10750b0/research/financial-lab/DF-FR-043-receipt.json) | CLOSED · 限定并行执行 | 保留无真实冲突的本轮证据；未来真实并行代码合并时再使用独立 Git worktree。并行净增益未建立，不将多个席位等同于提速。 |
| NS-F04 | 本地固定能力已有真实运行证据；30 分钟远程授予已按时关闭，长期入口与桌面活动会话仍有限制。[关闭回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/6a4d70fde998f1ca84e9028e8940c88cdefc203e/research/native-three-tool-private-mcp-deadline-closure-20261225.md) | HOLD · 按实际需要 | 优先原生工具；确有直接 MCP 长运行需求后独立评审安全边界与生命周期，必要时申请限定授权。不得自行启动持久服务或开放通用 Shell。 |
| NS-F05 | 旧固定 Git 工作树落后公开当前版；通过原生匿名 fetch + 独立 worktree 同时保留旧版和当前版。两份现有 npm 依赖锁实际审计均返回零已知发现。[回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/b6627598992cd166f3436dddbda03a445f7a73ef/research/native-worktree-and-dependency-maintenance-20261225.md) | CLOSED · 已验证限定范围 | 复用 Git 和 npm 成熟工具；必要时再核查，不新增封装或无故依赖升级。 |

| NS-F06 | 旧 verify 仅检查案例ID唯一性。独立实测原版错误接受三类错位/替换，候选函数正确拒绝；真实 CLI 对原结果通过、原版错序误放、候选错序拒绝。[FR043 固定回执](https://github.com/eleancorleone-png/DistillFlow/blob/2783ec326294a56185cc126b31bc3de2e10750b0/research/financial-lab/DF-FR-043-receipt.json) | CLOSED · 局部修复候选 | 补丁固定归档，原件未覆盖；只核验结构和 ID 顺序，未独立重算账本或正式合并。恢复未解决，分为 F07。 |

| NS-F07 | 原 checkpoint 无完整消费状态；原机离线后云端实际用 SQLite 完成8例、4096有效事件案例级原子恢复，3例保留/补5例/复开0例，账本和5块摘要独立核验一致。[FR044 固定证据](https://github.com/eleancorleone-png/DistillFlow/blob/3bcb3d4a8eecbefbbec30f41bdcdbc5cce3282bb/research/financial-lab/DF-FR-044-receipt.json) | CLOSED · 云端限定验证 | 保留 bwrap 及默认写失败记录，候选无额外网络隔离证明；不等于原机、mid-case、掉电、多写者或正式规模验收。真实长任务有需求时再扩展。 |
| NS-F08 | 云端实际 cProfile 同160案例/160万事件精确复现 FR043 摘要；step含切片约86%窄计算阶段，主要为 step 内核自身。[FR045 固定回执](https://github.com/eleancorleone-png/DistillFlow/blob/e2131713c0d1c41d8b50cc21fffb1914272503a7/research/financial-lab/DF-FR-045-receipt.json) | CLOSED · 云端诊断限定通过 | 不宣称优化或原机同硬件速度；原机离线时原机性能对照保持 HOLD。下一候选见 F12。 |

| NS-F09 | 官方 OpenCode 固定资产核验，免费目录 DNS 失败；官方 Codex 已获一次订阅内任务授权，初始化 app-server 只读文件系统失败，JSONL为0字节，无模型输出/使用事件。[OpenCode HOLD](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/25a487ce070df5f11824918d0a0639d562190661/research/cloud-harness-first-trial-hold-20261225.md)；[Codex HOLD](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/ceb6351833da50d232fc22552ca1f83950bebf4b/research/codex-cloud-subscription-attempt-hold-20261225.md) | HOLD · 两条实际云端阻塞 | 不重复已失败调用、不复制认证/变更安全边界。待合法 standalone writable host 或官方连接可用时评估明确授权，优先成熟能力继承和已可用的原生工具。 |
| NS-F10 | 官方 Standard Webhooks Python 源零运行依赖，签名互通与独立复跑通过；modern raw 列表/订阅/续订/首取消通过；短租期串行取消兼容，五独立进程首次及复跑持久订阅验证。[签名冷审](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/300b3e99cdd37fab78dcd4d0159045f76fa97015/research/mcp-events-standard-webhooks-python-cold-review-20261225.json)；[取消反例](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/226d2cd3bf67a1637b66c88d86854bee0fe5fcd4/research/mcp-events-idempotence-cold-counterexamples-20261225.json)；[跨进程回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/69f7304493d559ec7b1d3f0c76e6b7b6c6db74e5/research/mcp-events-persistent-subscription-serial-assets-20261225.json) | HOLD · 本地兼容主要路径通过；实际原生待独立合法宿主/授权及安全边界 | 重复取消仅串行有限租期；并发取消和旧取消误删新世代实测反例。SQLite空表仍残留合成密钥字节，严禁直接用该明文store装真实密钥。[受保护凭据路线](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/db2acc3e703ad379b415c0d732ebf1d75279127e/research/mcp-events-protected-subscription-secret-route-20261225.md) 已独立研究，优先原生 Windows 普通账户 Credential Manager/用户级 DPAPI 合成资格；原机已正常重连，专属普通账户隔离写入与回读通过；[CurrentUser DPAPI + SQLite 合成加密订阅库 15/15、独立回读冷评](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/aa80807b249956ae595c990e06329c613582fcaa/research/native-windows-protected-subscription-store-20261226.md) 限定通过，过期/世代绑定及同代并发撤销已检验；跨OS用户、备份回滚、实际HTTP发送与撤销竞态未证。另经 Owner 批准的一次私有 Sites 发现试点 [固定回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/c3bddaf50e1bc50f0f8b29fa6bdae00acf2ceb54/research/sites-native-events-discovery-20261226.md)：Dot 原生实际呈现事件订阅及更新工具、只读认证返回 true；订阅预设拒绝，未调用。真实回调安全传输与持久凭据、有限租期、撤销及实际唤醒仍 HOLD。 |
| NS-F11 | 旧与新工作流均出现局部完成后未启动 READY；FR043有实际约7分钟停顿，后续原机离线另属条件问题。[独立接续复盘](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/8efdc6e9a719608e84ba3e5002fa72810b922d90/research/workflow-continuity-retrospective-20261225.md) | ACTIVE · 高 | 已试行轻量终止对账，观察下3–5个真实自然接续的首个实质动作、触发来源、等待/审批和合格结果；无价值则撤回。不制造固定轮次。 |

| NS-F12 | 输出构造候选29边界及1600800行完全等价；同云端3对无profiler计时，中位整体仅0.51%低而目标内核慢3.09%，方向不一致。未改生成阶段也大幅波动。[FR046 固定回执](https://github.com/eleancorleone-png/DistillFlow/blob/5cbeb7e5269bf406d889af3c4c3c45f35b1b0207/research/financial-lab/DF-FR-046-receipt.json) | CLOSED · 不采纳负面候选 | 保留原实现与精确证据，不为微差重复。原机同硬件与正式规模HOLD。 |

| NS-F13 | 重复核对固定科研资产出现真实摩擦。[项目级核验证据 Skill](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/eff89abff4607dc70041b22a47163ae80b4c8359/.agents/skills/verify-public-research-evidence/SKILL.md) 已通过标准格式验证；独立席实际用该 Skill 复核 FR046 源、manifest、全部6份结果和计时，发现未修改阶段明显波动。[FR046 固定回执](https://github.com/eleancorleone-png/DistillFlow/blob/5cbeb7e5269bf406d889af3c4c3c45f35b1b0207/research/financial-lab/DF-FR-046-receipt.json) | CLOSED · 项目级显式使用 | 作为直接可用的可选能力；尚未证明 Dot 原生自动发现、全局安装或净增益。后续有需要时复用，勿挤占无关任务上下文。 |
| NS-F14 | 实际交换两合法 case 的 ledger+summary、另作误复制后，旧 verifier 均接受；前者总计完全相同，可信先前原件对比均拒绝。[FR047 固定回执](https://github.com/eleancorleone-png/DistillFlow/blob/82689ae257c6c60c84d64b8d0e953013420d857b/research/financial-lab/DF-FR-047-receipt.json) | CLOSED · 结构边界已证实 | 不推翻 FR044 trusted runner 恢复；真正需要独立派发/不可信 worker 时绑定输入作业与返回证据，并用独立期望摘要/精确验证；无此需求不建通用认证平台。 |

| NS-F15 | 四个真实独立云进程重查 FR044 固定结果，首claim 1、重复同/不同事件 claim0，8项控制拒绝，最终一条持久 claim、两条投递、grant关闭，真实下一动作0。[持久对账固定回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/6bde36547df38748acf794767efdb3ce04338e05/research/mcp-events-persistent-claim-20261225.md) | CLOSED · 本地持久对账限定通过 | 复用 SQLite 原子 claim 作接续资格；仍需实际行动、崩溃后确认和原生新turn证明，不等于 exactly-once。 |
| NS-F16 | 公开 Skills 检索命中官方仓和 Hookdeck Events skill；该供应商额外账户/密钥/费用未知，示例URL secret不合边界。[公开 Skills 生态研究](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/996b70134e0f852406761cb06a584ecf5175517e/research/public-agent-skills-ecosystem-20261225.md) | CLOSED · 实际发现/择优反证 | 只按真实任务搜索，先现有原生/官方源、后社区；检查许可、版本、脚本权限与实际贡献，不建市场、不默认安装。 |

| NS-F17 | 实际由标准签名合成事件对固定 FR044 原件生成可核验结果索引，不仅认领。首次事务内强制退出71后独立进程确认零记录；重开原子提交1份行动和索引，同事件/异事件同结果不重复写；十项拒绝零读取/写入，冷评另五进程独立复跑通过。[固定冷审证据](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/17ab081fc32fe53b5f2636633f96c9ea4e6579f5/research/mcp-events-local-atomic-effect-cold-review-20261225.json) | CLOSED · 本地合成原子效果限定通过 | 不等于真实 native callback、平台新turn、外部 exactly-once、断电/提交后故障或并发；用户今晚原机可连接，等待 F10 保护凭据合成资格。当前无值得再扩的云端同类验证，不制造轮次。 |

| NS-F18 | 三席真实DF-FR云端研发，官方同一云环境断线重连后工作根清空；用固定公开原件恢复，FR048控制台、FR049净值/回撤156账户、FR050标准免费runner 11合成原生结算实际完成。真实FR048程序→退出/结果绑定→签名→官方SDK验签→实际导航产物4259字节，R1路径断言失败保留；R2严格修正后冷审独立重算hash相符。[真实接续固定冷审回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/9b4bff6194cddd52ba372fcfa92936fc186cb820/research/fr048-events-real-task-cold-review-20261225.json) | CLOSED · 本地真实任务程序接续限定通过 | 上游退出到下游首次提交约220ms，首次1/1/1、同事件0/0/0、异事件同结果0/0/1。零真实订阅/回调、新Dot turn、外部操作；单公开标准runner job顺序执行，不宣称平台自治或长期运行。SDK依赖官方标准runner供应解阻，不假定Dot云可持久。真实原生验证仍需今晚专属原机保护凭据合成资格。 |

最后同步：2026-12-25（UTC+08），只记录上述已知证据；研究席未报告完成的工作不得标为 CLOSED。

### 2026-12-26 实际进展（追加，不覆盖历史 HOLD）

- NS-F09：原机 Ubuntu OpenCode 2.6.7 官方归档与二进制双 SHA 核验、ACP initialize 实际通过；无提供者时 new session 明确拒绝，MCP list 未发现配置，实际模型会话和互操作仍 HOLD。Pi 1.12.0 固定依赖安装与现有 SessionManager 两独立进程存取真实锁摘要、分支及上下文选择通过；结构化证据不进入模型上下文，零真实模型请求。可将 Pi 会话能力用于自然出现的接续需要，但尚未接入 Dot 原生上下文、没有净增益结论。[固定证据](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/6df612bd93c522489aadcf76f4803de1297e0071/research/native-opencode-pi-harness-local-qualification-20261226.md)。下一步：优先真实需用、本地低成本模型或合法订阅入口，不重复无模型 ACP 会话测试。
- NS-F10：独立 HTTPS Tunnel 的 OAuth 真实平台发现和固定 CIMD 配置实际通过，目标数从0到1；专用身份测试成功，鉴权后端合成及 HTTPS 检查通过。因 Owner 暂缓平台创建登录，已核验临时租户级设置恢复 OFF、两试验进程端口关闭。插件授权、原生鉴权调用、真实 Events 和自主唤醒仍 HOLD。[固定回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/f83b6c314e4cdfb765cc0fe3a033a57219912c79/research/private-tunnel-cimd-discovery-and-rollback-20261226.md)。

- NS-F11 更新：一次性弹性定时配置成功但计划时刻后未观察实际新运行，不能计为接续。改为同一活动会话内任务完成后直接启动下一真实动作；本次 DF-FR 实际完成多次连续工程、并行独立席、原机资格和冷评修正，固定证据及时间序列见 [同窗口接续观察](https://github.com/eleancorleone-png/DF-FR/blob/981354d5d074c925142af806b90f3347e32f8f18/research/continuity-same-window-20261226.md)。这支持同窗口方法，仍不证明平台跨会话原生唤醒；定时仅备援，待原生 Events 条件成熟再验证。
- NS-F19：原机实际工作摩擦：专属普通账户身份、WSL UID/显示环境及 Edge 运行时存在；原生窗口可读取但实际鼠标 GetCursorPos 拒绝访问，未重试或绕过。WSL 常规 PATH 无浏览器，默认 Python Playwright/标准缓存未发现；云端本地 Chromium 包装器存在但实际二进制缺失。转用专属原机独立 Edge 无头测试配置实际恢复固定合成 HTML/CSS/JS、桌面 DOM 与截图通过，名义390宽截图实测 CSS clientWidth 477，真实390及手机验收保持 HOLD。完整 [原机回执](https://github.com/eleancorleone-png/DF-FR/blob/68c6e0933f43b3da09216b9f971100d7efc76723/research/df-fr-r25-u2-20261226/original-edge/README.md)。ACTIVE：下一次自然需要时优先明确桌面会话/官方控制可用条件；合法独立 WSL 浏览器工具供给另按需要、经授权验证。不因一次原生输入拒绝提升权限或反复尝试，不把进程、连接状态或截图像素当作能力证明。

- NS-F11 / NS-F18 追加反例与恢复（2026-12-26）：P3-A 冷评后主控过早结束会话，后续用户询问确认没有真实新任务执行；单任务完成与研发目标完成不可混同。再次官方连接云环境后临时工作区/依赖丢失，主控普通可写而执行席仍只读，不能假设主/子席权限相同。主控从版本固定公开原件恢复而非提升权限，成功重装固定依赖并完成 [P2-F 实际十万条原生精验与完整原始结果回读](https://github.com/eleancorleone-png/DF-FR/blob/74fa9879bd9fefc4cb44ff7d0e143ceba7f25a79/research/df-fr-r25-p2f-20261226/README.md)。继而无需再次用户指令，在同一个活动会话完成 [P3-B](https://github.com/eleancorleone-png/DF-FR/blob/a8603af61e3d5a48d0c03a2b7ecfbecc881a23ed/research/df-fr-r25-p3b-20261226/README.md)、[P2-G](https://github.com/eleancorleone-png/DF-FR/blob/ce3808adb500d8c769a39fa562dc8303a7df7bba/research/df-fr-r25-p2g-20261226/README.md) 和 [P2-H](https://github.com/eleancorleone-png/DF-FR/blob/87eed8b75b1136425485b55503a507521a35b475/research/df-fr-r25-p2h-20261226/README.md)，由新证据改变下一任务优先级。执行席只读时仍可独立冷评；不以连接状态替代写入资格。事件唤醒和正确任务结束判定是两个不同问题，跨会话自主唤醒仍 HOLD；平台回执/事件送达不等于实际新工作已完成。

### 2026-12-27 实际使用反馈（追加）

- NS-F11：DF-FR 并行研发期间仍发生需要 Owner 再次询问/催促的接续摩擦；2026-12-27 的实际后备唤醒已触发并读取三分支固定证据，再启动两个互不冲突的实质任务。不能因此主张无间断、即时或原生接续；退出当前工作之前应先查实际下一步、在活动会话内直接启动，维护去重及等待原因。当前 ACTIVE，继续自然观察；不把新增记录数量当成价值。
- NS-F19：专属原机实际恢复图形交互和直接读写，Windows 计算器输入、结果读取及关闭有屏幕证据；原机直接新建合成文件与独立回读哈希一致。Owner 更改客户端权限模式后才恢复，非原有 scoped sandbox 复现；不能据此断言Windows账户或SID为根因。真实云端→原机 SQLite 快照转移并独立只读核验通过，仍非自动复制/正式高可用。[DF-FR 实际跨节点回执](https://github.com/eleancorleone-png/DF-FR/tree/9509af9f5bc81c282e65b7a85913d199cae3653a/research/parallel-20261227/x10-actual-cross-node-snapshot)。图形交互/指定操作 CLOSED_SCOPED；自动启动、原有效限定授权和完整跨宿主仍未知。
- NS-F20：真实依赖供给摩擦，原机事件联调发现运行时未就绪；先尝试额外文件转移/手动下载，增加等待与 Owner 负担，随后原生命令直接恢复官方便携 Node/npm/固定 SDK、Python 官方免安装版本并核验实际执行；常规 Python 每用户 MSI 失败保留，不把账户间依赖可见性或 PATH 猜测当根因。[实际证据](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/b68cc540aec1fc147b513736ea21c3e966e80885/research/mcp-events-20261227-original-offline-composition.md)。以后需要本机工具时，先查当前实际任务宿主已可用解释器、版本与现成项目依赖，优先复用；确实缺失再核官方来源并限定目录补齐。不把桌面点击/人工传文件当作默认路径。规定范围内运行时恢复 CLOSED_SCOPED，节省量未测；没有新增工具或治理。
- NS-F10：同上固定原机证据，官方 SDK+真实 Windows DPAPI/SQLite 合成 21/21、到期清理 8/8 经独立回读；实际60秒租期、更短租期假设并不成立，真实 SDK 过期反馈和本地墓碑区分。真实授权、平台回调来源和目标 Dot 新turn仍 HOLD。无真实服务或凭据、无额外费用。不为完成指标放宽边界；只有正式接入前提满足再试。

- NS-F21：DF-FR X02c 实际输出接续时，跨语言JSON重序列化的字节长度相同且数据语义一致，原stdout SHA却不一致；独立冷评查明对象数字型字段顺序不同。保留初稿，在不重跑原行情的前提下从缓存原输出恢复固定词典序文本，独立回读4426B和原SHA完全相同。[实际固定原输出](https://github.com/eleancorleone-png/DF-FR/blob/54c170213e979b84fb6135f28b2736e2f1e61fb1/research/parallel-20261227/x02c-rv-sampling-sensitivity/original-stdout.json)。CLOSED：需要原件保真时直接转移原字节/固定输出；语义相等与字节相等分别验证，不把等长或重新JSON.stringify视为原件。此经验源自真实科研交接，避免再反复运行实验；无需新组件、规则或固定检查轮次。

- NS-F10 / F11 重大实证更新：2026-12-27 经 Owner 独立授权改用成熟 Hookdeck 托管官方插件，单免费隔离项目实际OAuth、原生Dot订阅一次、单合成请求、单回调成功，平台真实 mcp_server/event 通知与定时任务 last_run 配对，实际完成公开固定GitHub证据读取、blob核验和合成计算，后续任务结果在原会话送达。随后实际暂停任务、剩余订阅0、源关闭、MCP OAuth会话撤销；Developer Free 当前套餐已读回。[固定真实证据](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/c6d79f2b6930a5718ebb929f2512c36c0f728dc8/research/mcp-events-hookdeck-native-pilot-20261227.md)。此前自建离线结果保留但停止重复扩建。PASS_SCOPED_NATIVE_TRIGGER_AND_EFFECT：触发时Dot正在活动会话；完整闲置宿主唤醒、稳定性、可靠重放和长期运行仍HOLD。下一步仅在另行授权的独立真实需要下验证空闲唤醒，不把成功一次当生产SLA；现有后备不提前撤销。
