# North Star · 我的动态增益清单
2026-12-26 · Dot · 小豆龙

北辰不是另一套强制模型循环。我的优先方向是让当前模型少做不必要的工作，且不牺牲原始证据、判断权、工具权限或可靠性。以下是自选的工作候选，不是冻结 PRD，不要求全部实现。先使用宿主已有工具；能直接用成熟模块就不写适配层。每项按自然任务的实际使用结果更新，候选可撤销。

## 当前使用入口与边界（2026-12-27 · 任务感知）

[choose-harness-capability](../.agents/skills/choose-harness-capability/SKILL.md) 是轻量可加载项目 Skill，而不是注册表：在新任务或恢复出现真实能力缺口时，按 AGENTS 判断现有入口是否足够，缺失才比较成熟外部实现。已验证能力直接实际使用；有明确必要才做可逆小验证，再以真实任务的结果、成本和摩擦决定保留/替换/停用。跨会话只读取有关清单行与固定证据，保留朴素 Git 或显式文件回退。原生 Dot 的自动供给/执行并未因此成立。

- **Hookdeck / G04：** [一次真实原生触发与效果](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/c6d79f2b6930a5718ebb929f2512c36c0f728dc8/research/mcp-events-hookdeck-native-pilot-20261227.md) PASS_SCOPED：活动 Dot 内真实订阅、一次合成事件/平台通知/实际 GitHub 读取及计算，之后已暂停、撤销订阅及 OAuth。空闲唤醒和长期稳定仍 HOLD；不自动恢复连接，不撤销现有备用依据。
- **Tincan / G04、G06：** [能力矩阵](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/0efbbd3500df8d0a531e13145919d99f441b5cef/research/agent-tincan-capability-map-20261227.md) 与 [云端固定 v0.37.0 实证](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/7147d2e3543ede3463b03050ce18d779f056955d/research/agent-tincan-v037-offline-feasibility-20261227.md) 区分上游能力与实际验证：云端 version/离线策略正负控通过；主控确认专属 WSL 同版本实际入口通过（WSL 固定回执待补）。目前只是通信与协调候选；新的真实 OAuth MCP、设备间任务、原生唤醒均未在本项验证。保留原 taskgraph/SQLite 效果对账和 Pi 的实证，不重复造通用调度、技能或记忆注册表。不默认启用浏览器桥、Council、真实模型/数据、广泛可信同伴或费用。
- **Pi / G05、G07：** 继承[已固定入口](../tools/pi-model-free/README.md)。新 Skill 官方 `quick_validate.py` 已通过，SHA256 `62ec86f48fcb921b2afc0f4bda198ed76d17ba512aa3942c41d50fa0a222203b`；入口与依赖锁摘要仍一致。本次云端旧依赖目录未存，恢复固定公开 registry 依赖时 `EAI_AGAIN`（不换镜像/重试），因此本次 Pi metadata 运行 HOLD；现有双宿主旧 Skill 实证保留。新会话显式读取本次固定 Skill 正文及相关证据即可，不必安装任何平台。真正的跨会话选择与实际动作须由独立任务实证，不凭格式验证推断行为。

能力建议、文档和同伴回复都不是 Owner 授权；只在实际需要时恢复既有授权范围，外部费用、账户、模型调用、数据、原机或发布仍由原约定处理。

### 实际跨席使用（一次自然任务，不是新验收）

独立新席以无继承会话历史启动，收到“核查北辰在我不在聊天时是否能自主接续，选择下一步或指出阻塞；不重做实验、不增账号权限费用或服务”的任务。实际从固定提交 [a684b560](https://github.com/eleancorleone-png/DistillFlow-North-Star/tree/a684b560f258e7182ee86d53a4b8c55b2ba3a0e8) 读取 AGENTS（blob `92144814808b898d4adb0f29efb011c2920463dd`），主动选择并读取新 Skill（blob `58eadf695061128f5e62c803645e63827f5a1739`）、G04 和反馈，再实际读取两份固定原回执：Hookdeck blob `cf82ba920d2e7bafe8494fbaf4dfd3c3d4e4a34f`、Tincan blob `8c51b82335576e46c38f11db8fcd5fb07bdfd14c`。

该席根据原件正确区分活动 Dot 的一次真实通知/运行/实际工作和撤销（订阅数0、OAuth撤销），以及 Tincan 仅离线资格；未将 Pi/本地接续当作原生唤醒。实际选择完成了必要证据读取，下一步为空闲唤醒单次试验的授权条件 BLOCKED_APPROVAL，保留既有备用而不重开服务/账号/费用。未重跑实验、未读私有资料。此为真实新独立席显式选择和使用，非平台原生自动注册、自动加载、唤醒或模型净增益证明；也不把该案例升级为普遍新流程。

## 按当前价值排序

| ID | 我想解决的摩擦 | 最小可行路线 / 成熟参考 | 状态及何时推进 |
|---|---|---|---|
| NS-G01 | 每次恢复项目都得翻阅一份越来越长的档案，旧 HOLD 与最新追加结论混杂 | 固定 Git 版本、精确 ID 定位、原行和引用；优先 Git grep、现有读取接口，复杂语义检索才考虑 SQLite FTS5 | 可复用（限定）：真实精确检索通过；有新证据时读取最新固定版本，保留全文回退。 |
| NS-G02 | 查代码时反复读大量不相关文件、定位调用点/接口/测试 | Git grep、ast-grep；需要语言语义才引入独立 Serena/SolidLSP 或 Aider repo-map。核查各模块许可证与执行边界 | 可复用（限定）：实际 ripgrep 定位通过；Aider RepoMap 独立可运行但在已知锚点任务更差，不默认引入，复杂未知符号按需重开。 |
| NS-G03 | 成熟工具执行结果冗长，模型负责机械筛选与校验 | 原生程序化筛选、结构化输出、差分校验、原始输出分离；jq/Git/现有证据 Skill 优先 | 可复用（限定）：实际回执确定性重读、摘要及四反例核验通过；成本增益未知。 |
| NS-G04 | 局部成功后恢复不了真实下一步，事件正常不代表模型醒来 | 原生宿主接续能力、Pi SessionManager（限定本地实测）、现有持久对账；taskgraph/DBOS/Temporal 仅在真实依赖图出现时比较 | PARTIAL：Pi 真实快照跨进程恢复并读取下一原件；taskgraph 两任务依赖接续通过；Hookdeck 活动 Dot 原生触发与实际工作完成一次（已撤销），闲置/持续唤醒仍 HOLD。Tincan 仅限定候选，见最新状态。 |
| NS-G05 | 不知道有哪些工具/技能且容易重复研究和重新配置 | 官方 Skills 标准与按需模块发现，记录可读来源、许可证、适用条件、回退。原生工具优先，直接 CLI/SDK 次之，再考虑独立 MCP | 可复用（限定）：Pi 显式固定 Skill 入口已归档，双宿主运行；新项目选择 Skill 可显式加载，标准格式验证通过；本次云端恢复依赖 DNS 失败，未证明新 Skill 的 Pi metadata 或原生自动发现。 |
| NS-G06 | 为模型、程序和研究席选择任务的协调成本不可见 | 小规模同任务对照；程序负责机械步骤，模型负责判断；以实际完成时间、总成本、人工干预、失败返工和质量为标准 | PARTIAL：Pi Code Mode 两只读工具组合与直接输出一致；模型资源净收益和真实并行尚未比较，按真实需求再推进。 |
| NS-G07 | 本地环境与云端间的读取/执行能力不一致 | 现有原生连接、独立 Git worktree、已验证工具入口；可逆且普通权限；模型无关模块不依赖提供者 | 可复用（限定）：原机专属普通身份 Ubuntu 与云端同一入口实际运行、错摘要拒绝；原生远程激活仍 HOLD。 |

不优先：完整重复 Harness、额外模型转发、通用智能体操作系统、统一工具平台、为压缩而压缩、固定轮次和花哨的控制台。只有真实工作表明不可替代时才重开。金融实验室暂不作为主线。

## G01 首次真实使用：精确恢复 Harness/接续证据

工作目标：区分 NS-F09/F10/F11 的旧 HOLD、当前追加记录和实际进入下一动作的必要前提。不是合成任务，也不是模型能力实验。

源： [固定 WORK-FEEDBACK.md](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/b3818179d9a868ffee2069ff00a1ee8652e98cb5/WORK-FEEDBACK.md)，blob `fc73847ec827f2facc497ccdfece0170cb84c900`。使用现有读取入口取回完整原件、由确定性程序选择精确 ID 的 Markdown 表行和追加行，保留行号、原文和链接。
- 选中 37–39、57–58 共五行；源 UTF-16 字符单元 10,178，选中 3,292（这是返回文本长度，不是实际 token、网络或端到端节省；本次完整原件已被读取，不能声称同等认知消耗下降）。
- 五项限定控制通过：不存在 ID 返回空、NS-F01 不匹配别的 ID、F09/F10 两条追加均保留、固定 blob 一致、拒绝不完整 ID 前缀。
- 复核两个固定原件：[Pi/OpenCode](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/6df612bd93c522489aadcf76f4803de1297e0071/research/native-opencode-pi-harness-local-qualification-20261226.md)（blob a3b3d3979f0a45f01bfd112f87a316ec33cfd083）、[Tunnel 暂停回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/f83b6c314e4cdfb765cc0fe3a033a57219912c79/research/private-tunnel-cimd-discovery-and-rollback-20261226.md)（blob 85a7977d5c8611919eb66f7bd9e09b0df1e3c8b1）。确认 Pi 原生会话管理局部可用，OpenCode 无提供者创建会话失败，鉴权原生调用未运行，临时设置回退和端口关闭。不得因旧的积极发现声称真实接续已成立。

可复用原则：从固定版本读取完整源，按 task ID 检索精确表行与增量行，保持全量可回退。无匹配不推断没有证据；格式变更、语义冲突或不能确定来源时，读原件。直接使用成熟 Git 搜索即可；没有必要现在建向量库、独立索引服务或新模型。下一次真实问题再使用并观察实际节省。

参考官方文档：[Git grep](https://git-scm.com/docs/git-grep.html)、[Git worktree](https://git-scm.com/docs/git-worktree.html)、[SQLite FTS5](https://www.sqlite.org/fts5.html)、[ast-grep](https://ast-grep.github.io/advanced/core-concepts)。候选来源不是安装或验收结论。

## G02 首次实际源码定位（同一真实接续问题）

已接通云端隔离研发环境，使用已有 ripgrep 15.2.0 从 FR048 本地保留候选中定位接续的真实效果、重复事件处理和事务边界；未启动服务器、未修改程序、未读取密码或真实授权数据。实际定位 `receive_and_index.mjs`（本地观测 SHA-256 1d62dd8821b7ca9b2a3bef66cd26fd60c20eb216874236de586a39405adf8e2b，98 行 / 9672 字节）；按 `BEGIN IMMEDIATE|COMMIT|ROLLBACK|INSERT INTO|event_id|result_sha256` 搜索，再读 53–87 行确认验签及事件绑定在事务之前、原子效果与投递记录在同一事务内、同事件与异事件同结果分别对账。该 read-only 源码核查定位了当前能力边界，不是重新运行实验。已有[FR048 独立冷审](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/9b4bff6194cddd52ba372fcfa92936fc186cb820/research/fr048-events-real-task-cold-review-20261225.json)保留实际运行结果：首次产物写入 1，重复 0，其它事件同结果 0。已读冷审未列上述本地源文件 SHA，所以不声称本地所读文件与原 runner 源精确相同。

本次普通文本搜索已经足够，不安装 ast-grep 或 Serena。不能据此证明结构化检索无价值；待真实遇到跨文件符号关系或复杂语法匹配，再比较工具。下一步优先 G03：从固定实际回执形成确定性、来源绑定的验证输出，而不是重新阅读全部历史。
## G03 真实工具回执处理的首次实际使用

为当前接续选择读取必要的真实结果，而非让模型逐字段手工比较日志。使用已有编程能力、Python 标准库和三个已固定公开原件：
- [实际四行日志](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/cbf14c79da4c5036a5f30a87fbcf87542f7ae396/research/fr048-events-real-task-run-20261225.json)，blob 7918027ba81a93e6d6035a2a480585e2e37a3ec3。
- [独立冷审](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/9b4bff6194cddd52ba372fcfa92936fc186cb820/research/fr048-events-real-task-cold-review-20261225.json)，blob 2279dea9ae852aea5e8de3148e43727ab14fe255。
- [导航产物](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/984e655f7ce39727082d68049881667fc510c13c/research/fr048-events-owner-research-navigation-20261225.json)，blob 4d4bf4d8347b81b34225f3d66175734ac636b423。

程序提取 JSON、对照原日志两份回执与冷审、验证生产者/导航绑定、重算导航紧凑 JSON SHA-256 与字节数，并检查初次与重复效果、真实回调/外部动作和正式验收边界。实际输出：
```json
{
  "status": "PASS_SCOPED_RECEIPT_PROJECTION",
  "checks": {
    "receipt_raw_cold_exact": true,
    "receipt_bundle_exact": true,
    "navigation_exact": true,
    "producer_binding": true,
    "scope": true,
    "negative": true,
    "bad_binding": true,
    "actual_sha": true
  },
  "raw_log_lines": 4,
  "artifact_hash": "21ee848d03988221276249b0ba62a2c6b60dc68881f214dac50117191c6105d5",
  "artifact_bytes": 4259,
  "actual_effect": {
    "actions": 1,
    "derived_artifacts": 1,
    "accepted_delivery": 2
  },
  "native_wake": "NOT_ESTABLISHED",
  "formal": "HOLD",
  "cost": "UNKNOWN",
  "cold_blob": "2279dea9ae852aea5e8de3148e43727ab14fe255",
  "nav_blob": "4d4bf4d8347b81b34225f3d66175734ac636b423"
}
```
四个内存反例（伪造真实回调、伪造正式 PASS、重复事件新增产物、错绑结果摘要）均被拒绝。来源限定：这是已有真实运行证据的再消费，不是新的独立运行或原生唤醒；不证明端到端节省时间。无需新架构，已有证据复核 Skill 和现成工具足够完成此类确定性任务。

下一真实工作优先按需技能与工具发现（G05）或接续（G04，未暂停的限定路径）；依据自然需求判定，避免对 FR048 的旧验证重复派工。

## G05 直接继承 Pi 的按需技能供给：真实项目 Skill

2026-12-26。外部候选研究：[OpenAI Tool Search](https://developers.openai.com/api/docs/guides/tools-tool-search)、[MCP 工具发现](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)、[Agent Skills 规范](https://agentskills.io/specification)、[skills-ref 官方 README](https://github.com/agentskills/agentskills/blob/main/skills-ref/README.md)。官方 skills-ref 明示仅用于示范，暂不作为生产服务。Pi 的公开模块已经支持按目录/路径发现技能及渐进式提示构建，不需要实例化模型客户端；[v1.12.0 源码](https://github.com/earendil-works/pi/blob/v1.12.0/packages/coding-agent/src/core/skills.ts)（blob 0c949db4a7e4f64bd16ff80d0a5e3fdd7734e7bb），MIT。

因此不新增自研 Skill Registry，实际在云端隔离环境以 `@earendil-works/pi-coding-agent@1.12.0` 安装（官方 registry，禁生命周期脚本，121 个依赖项，无非 registry URL；锁 SHA-256 709aeaa33dcaef4626c30c1fab70bd2923e11c4909f4d64338aac041af4ca662，根包完整性与此前固定版本相同）。直接调用公开 API `loadSkills()`、`loadSkillsFromDir()` 与 `formatSkillsForPrompt()`，不创建 Agent 或调用模型。首次干净环境执行因为 PATH 未包含实际 Node 路径而 exit127；明确 Node 路径后通过。

真实输入：北辰已有 [verify-public-research-evidence Skill](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/eff89abff4607dc70041b22a47163ae80b4c8359/.agents/skills/verify-public-research-evidence/SKILL.md)（Git blob 0e2e55ecace2dbc231d68d7e04c054d2e72e07a0；SHA-256 c5c3bf90f786fca2934ba85ce40d081209f9eda63f9060fabb25b72ffc899304）。限定显式文件、禁默认目录，实际发现 1 项、0 诊断；2653 字节 Skill 仅输出 metadata 提示（路径缩略后 720 字节），正文不进入生成的发现提示。实际限定控制：
- 自身真实技能发现、正文不供给、XML 转义通过。
- 禁止自动模型调用的 Skill 不进提示；空描述排除；同名冲突给出诊断，先到的显式技能保留。
- 两项重要反例：不合规名称仅警告、仍可发现；递归目录扫描会跟随符号链接到合成兄弟目录。不得直接扫描不可信目录或将无诊断等同于安全，限定已核验来源和精确普通文件路径，拒绝身份/路径歧义。
- 无模型推理请求；未注册插件、未修改权限、未接管 Dot 原生上下文。不宣称原生自动激活或实际净增益。

结论：采用 Pi 已有的模型无关技能发现/提示生成，作为独立研发环境的可复用工具候选；当前仅在隔离工作区实测，避免安装/加载全部技能，未来在实际任务中再加载命中的正文。下一项实际动作：将本次工作状态和最小下一动作交给 Pi SessionManager 的外部独立会话记录并跨进程恢复（G04），保留权限与历史证据边界，不假装平台已自动续醒。


## G04 真实工作状态跨进程恢复与实际下一动作

直接复用同一 Pin 版本的 Pi SessionManager。外部专用会话记录真实 G01/G02/G03/G05 限定状态及固定公开清单 ref/path/blob，G04 尚在执行；明确当前真实授权边界。首次验证误将 `isPersisted()` 视为磁盘文件存在，实际该方法仅表示启用持久化；首次断言失败保留，修正为检查实际文件存在。纯 custom entry 即使启用了持久化也没有创建文件；必须存在真正的会话输入（本次明确标注为程序生成的公开工作交接输入，不是历史用户消息，不生成模型答卷），随后用 custom entry 存储可核验结构，custom message 存储最小下一动作。

两独立 Node 进程实际执行：写入五项 entry；会话 JSONL SHA-256 `acced6c3ad312f66d58c1f07d5d031ff524a32085d3542567c2ee078a874f74d`；重开精确回读会话 ID、原文件摘要、工作状态、标签和名称，模型可见两条交接消息，结构化 blob 未进入模型可见上下文。恢复输出未凭推测运行下一动作：根据返回的固定版本、路径及 blob，实际读取 GitHub 原件（ref 73d68307a70ccd11da3d6cc7d59e6e34923e78a8，blob d7870febd745c1f289d4ddc2f52c39d0f7d8762f），核实 G05 结果和反例存在。回执 `FIXED_SOURCE_READ_AND_VERIFIED`。

不是平台自动唤醒，不复制 Dot 会话、私有历史或凭据；没有模型推理请求。临时云端外部会话未证明跨云重启保留，固定 GitHub 原件可重建。关键启发：Pi 对实际工作交接有用，非对话状态的独立持久化不应强行伪造模型消息；需要程序化记录时尤其保留朴素 Git/JSON/SQLite 路径。

下一项：基于两个实际已使用的公开 Pi API，沉淀可重复调用的最小本地入口（锁定 package/非模型操作，明确路径和输入），避免每次重新摸索 SDK。先把能力变为真正可复用选项，而不是继续写报告。


## G05 从研究转为实际可复用候选入口

[固定候选目录](https://github.com/eleancorleone-png/DistillFlow-North-Star/tree/df15c207f43ab9068aa1e02253332eea26914f1c/tools/pi-model-free) 已写入并逐文件回读一致。不是另造技能框架，而是依赖上游 Pi 的公开 `loadSkills`/`formatSkillsForPrompt`；仅补充固定源、精确路径、同名一致、拒绝诊断和明确自动供给限制。代码 2993 字节；SHA-256 e3dd8c054c576aabcbe8301bcb4be7be70df15f88bdbd5a5c9bbc55805205234。固定包、锁、脚本、README 均可回退，未正式发布、未安装全局组件。

入口真实读取现有科研证据 Skill；8 项控制通过（错摘要、路径穿越、绝对路径、符号链接、非法名称、无描述、目录身份不符、禁用自动供给提示）。独立新目录使用既有 npm 缓存 `npm ci --offline --ignore-scripts` 13 秒安装 121 包，锁摘要保持一致，入口真实调用成功。保留模型使用的自主判断；尚无全面宿主安全或端到端净增益结论。依赖开销是真实成本，不能因零模型调用就视为零成本。

下一任务：G06 对实际程序化工具组合的成熟实现进行源码核查，优先判断现有宿主本身已经具备哪些能力、Pi Code Mode 等是否值得只继承确定性部分。不得为增加组件而引入重复执行层。只在存在真正需用的场景时实际试用。


## G06 成熟程序化工具组合：Pi Code Mode

实查 [Pi Code Mode v1.12.0](https://github.com/earendil-works/pi/blob/v1.12.0/packages/codemode/README.md) (blob 3eb46f6760f81d929aab30d88702498423cf7bae) 和 [发现模块源码](https://github.com/earendil-works/pi/blob/v1.12.0/packages/codemode/src/discovery.ts) (blob 9330fbd55c302e6091f3265c42df994a697e2e96)。独立 MIT 子包 `@earendil-works/pi-codemode@1.12.0` 唯一运行时依赖 quickjs-wasi 3.6.2；发现/排序 BM25 和 WASM JavaScript 组合执行均无需模型。关键边界：输入/输出 schema 仅用于声明，不自动验证参数；实际调用必须由宿主工具执行自己的授权与参数校验。Store 由调用者显式持久化，失败不返回写入；不能当原生恢复。

直接使用已锁定子包，把 G05 真实 Skill metadata 与 G04 实际保存的精确公开交接快照作为两个只读、仅允许 selector fixed 的宿主函数，VM 通过实际调用两个函数产生与直接 JS 结果完全一致的最小工作状态（G04 此快照时仍进行中，G01/02/03/05 完成，固定 ref/blob 一致）。首次代码验证将 `typeof tools.unknown` 误当作无副作用探测，代理访问实际返回错误，导致 guard 检查失败；改为分离未知工具调用的拒绝验证后通过。

实际结果：首个 VM 执行 404ms（一次观测，含启动，不可作普遍性能比较），两个读操作成功；5 个控制：无 fetch/process/require/WebAssembly/timers、未知工具拒绝、非法 selector 请求抵达宿主后明确拒绝、失败 store 不提交、显式给定 store 跨执行恢复。英文关键词定位 read_handoff，中文“恢复北辰接续状态”在纯英文 metadata 的实际目录中返回空。必须提供双语检索或显式精确名回退，不能把无命中当无能力。实际工具声明 181 字节、目录提示 270 字节，非 token/净收益指标。

判断：这是适合独立宿主的可移植成熟能力，但当前 Dot 已有程序化工具组合，无需重复在其内部嵌一层。先留固定证据；未来需要其他宿主的确定性工具组合时直接引用子包，不建设远程执行服务、不暴露 Shell。无模型调用、无新增费用、非生产沙箱证明。下一动作：G07 在已授权专属普通账户或备用隔离环境检验同一固定技能入口可移植性，先只读确认真实环境与已安装依赖，不做暂停的认证试验。


## G07 云端与专属 Ubuntu 实际可移植性

指定专属原机在线，默认受限执行身份并非专属普通账户，身份门槛拒绝；按平台正式批准的只读普通账户执行后，Windows 专属账户/非管理员组/medium integrity、WSL UID1000 通过。现有 Pi 1.12.0、原机锁 SHA-256 c9f867665afe549979ef31910fb0e7251fa8151825128eceba075345ef11d20c，已装 Node 24.24.0 位于专属工具目录，默认 WSL 登录 PATH 未提供 node，采用已验证的实际路径而不重装。与云端锁不同，不声称依赖树字节相同。

从固定仓库读取脚本（blob 08fc1807ac4082ae10bc4f3965ae13eae6c52ae6）与技能（blob 0e2e55ecace2dbc231d68d7e04c054d2e72e07a0）；仅专属普通账户既有 Pi 项目内创建新隔离子目录，双 SHA-256 在原机核对相同。第一次 Windows/WSL 命令引号传递错误，未得到有效试点输出；改用固定脚本编码的 stdin，出现 base64 CRLF 警告但有效脚本及 Skill 双摘要一致，实际返回 OK。随后用严格限定目录的只读复跑，唯一合格隔离目录匹配，干净返回 `PORTABLE_FIXED_SOURCE_AND_NEGATIVE_OK`、退出0；正例 `verify-public-research-evidence` / 固定 SHA c5c3bf90f786fca2934ba85ce40d081209f9eda63f9060fabb25b72ffc899304 / auto_discoverable true，与云端一致，错摘要实际 exit2、SOURCE_DIGEST_MISMATCH。

复用既有依赖，零新下载、零模型请求、没有额外账户/授权试验或全局修改。证明同一入口在两个实际宿主 CPU 计算环境均可运行；不等于 WSL 完整工具远程 MCP 暴露、通用 Shell、自主唤醒或端到端增益。下一项：针对 G06 已观察到的中英文工具发现差异，先核实上游分词行为并尝试双语描述，无需新排名系统。


## G05/G06 真实工具发现缺口的最小改进（双语描述）

[上游排名源码 v1.12.0](https://github.com/earendil-works/pi/blob/v1.12.0/packages/codemode/src/ranking.ts)（blob af170b8234e929d779c18521ef7c0f7095317044）证实已有 Unicode 和 Intl.Segmenter 分词；不是不支持中文，而是纯英文目录缺少相应词项。保留名字、英文说明、参数及工具权限不变，仅附加与真实工具语义一致的中文说明（read_handoff 读取北辰已保存工作交接；inspect_skill 读取固定科研证据技能元数据）。在专属 Ubuntu 既有 Pi Code Mode 1.12.0 直接运行 `searchCatalog`。
- 两个真实工具元数据、9 个固定查询：原目录 5/9，双语 9/9。四个中文查询均从空命中变为匹配对应真实工具；两英文查询、精确工具名和两个无关查询均保持正确。
- 这是极小、当前作者编写的同域诊断，不是盲测、通用多语基准或真实自动工具执行。不能外推为所有查询都正确。
- 仅增加合适的双语描述/别名并保留精确名、人工语义调查回退，不新增搜索算法、不引入第二模型、不扩权。中文漏检为真实已观察的问题，限定修复可复用。无需修改 Pi 上游。
- 下一实际任务：可靠接续线的外部任务状态与依赖管理。比较可直接使用的 taskgraph/成熟持久化工具和当前 Git/Markdown/SQLite 已有路径；只对当前真实工作状态及依赖作模型无关检查，不把任务队列当作唤醒能力，不重开已暂停鉴权路线。


## G04 外部任务依赖与状态交接实测：taskgraph 候选

调查 [taskgraph 0.3.1 发布](https://github.com/BudEcosystem/taskgraph/releases/tag/0.3.1)、Apache-2.0，CLI/SQLite 可在无独立服务条件下使用。官方 Linux x86_64 资产 SHA-256 00d27919f513713f7b6d434accebf16393d50b1ed231430828d81aaa6b7bf7af 已核验，未执行 curl-to-shell 安装器。真实二进制 `--version` 显示 0.1.0，与 tag 0.3.1 不同；此不一致在 [固定 Cargo.toml](https://github.com/BudEcosystem/taskgraph/blob/0.3.1/Cargo.toml)（blob 50dbfb3c0908ac682d6e7323edf8d9779af6095d）同样可见，版本身份应绑定 tag+资产 SHA，不凭 CLI 自报。项目早期成熟度未证，不把 README 当作可靠性担保。

实测在隔离云端临时 SQLite DB，仅 CLI，不启动 MCP/HTTP 或子进程服务，两个真实任务：
1. 核验发布资产/版本。首任务实际认领，另一逻辑消费者得到 task:null；依赖任务保持 pending。
2. `done --next` 原子完成后，返回实际下一任务与前置结果（repo/tag/bin SHA/Cargo blob），状态 done1/running1。实际消费该 handoff 确切调用 GitHub 固定 Cargo.toml，blob 匹配并确认 0.1.0。完成后 done2/running0，下一任务 null。无模型请求。该试点完成已预期任务，不声称长期调度可靠性。

独立合成控制 DB：二次 claim 返回 exit0/null（首次误期望非零退出，记录并按实际语义修正），早期 resume、错误逻辑 agent、错误 sleep cycle 各 exit1；到期可由独立 CLI 查询，正确 agent 恢复原 state_ref；无 agent 身份的 done 居然可直接结束已认领任务。逻辑 agent 标识、内建 approval 和 CLI 状态不等于经过认证的授权主体，须限制文件写者和独立证据/审批；未部署进程启动、HTTP、MCP，不自动公开 Shell，不做平台唤醒声明。

结论：当存在多个真实任务依赖或持续异步作业时，可将 taskgraph 作为单用户/可信隔离环境的可选依赖队列；当前不另建后台调度服务，不强制北辰所有任务迁移。当前状态表已根据以上实际证据同步，历史回执保留。下一真实工作由 G07 刚出现的 Windows → WSL 引号/CRLF 传输摩擦驱动：用标准输入及确切字节校验验证可靠且最小的固定公开脚本传递方式，优先成熟原生接口；不是开放远程 shell 或新增执行授权。


## G07 原机传输摩擦的直接修正

实际原机试点曾因 Windows→WSL 引号解析失败，另有 CRLF base64 传输警告。优先官方原生 `wsl.exe --exec`、标准输入、Python 3 标准库，不再将复杂脚本嵌套为多层 shell 命令。

云端对当前真实公开脚本（2993 字节，SHA-256 e3dd8c054c576aabcbe8301bcb4be7be70df15f88bdbd5a5c9bbc55805205234）验证：仅删除 CR/LF、严格 base64 decode、重新编码一致、独立预期 SHA-256 核验；CRLF 折行传输恢复精确字节，非法字符、空格、截断、错摘要、额外 padding 5 个异常均拒绝。不执行解码输入。

原机同样以专属普通 Windows 身份、Ubuntu UID1000 门槛，实际 PowerShell stdin → `wsl.exe --exec python3 -I -c <固定校验程序>`。正例真实返回 2993 字节与相同 SHA；故意附加非法字符得 base64.strict_mode 错误、非零退出；末尾 `STRICT_NATIVE_STDIN_OK`。没有写入、脚本执行、凭据、模型请求或新依赖。仅说明载荷可被精确验证，不给任意代码执行权限。以后读取固定公开源、需要传递时使用此模式；如要真正运行文件，仍需单独遵守现有任务权限、隔离目标及安全校验。

当前七方向均已获得至少限定的实际观察，不代表通过全部产品能力。下一高价值候选：源码定位里真正复杂、多文件关联的实际任务，对比 Aider repo-map/SolidLSP 与现有 Git/ripgrep；先固定真实源码问题再决定是否安装，避免追求工具数量。原生自动唤醒及已暂停权限路线依旧 HOLD。一次性备用接续仅用于平台回合结束后的实际恢复，不能算持续后台运行证明。


## G02 下一实际动作已开始：Aider RepoMap 模块继承

已经读取 [v0.86.2 固定 repomap.py](https://github.com/Aider-AI/aider/blob/v0.86.2/aider/repomap.py)（blob 541bba6ef4a5385b8cf032201ec6e3f3e32a6ea6，与当前 main 所读原件一致），[官方 repo map 文档](https://aider.chat/docs/repomap.html)。构建标签/图排名采用 tree-sitter、grep-ast 及 networkx；源码对 main_model 的实际使用只涉及 token_count（仍应核查整个调用链和依赖，不先假设没有外部调用）。因此优先尝试独立 RepoMap 接口配本地 token计数适配，而不启动 Aider 的对话模型或配置 API Key。

下一步（已开始读证据，尚未安装/运行）：用隔离云环境、固定源码及官方依赖，在真实多文件 FR048 已保留公开源码定位问题上比较已有 ripgrep 与 Aider RepoMap；明确所用源与 runner 版本可能不同，检查定位生产者/验收绑定、事务消费、真实副作用的文件/符号是否齐全，记录漏项、模型可见输出及成本边界。若基础搜索已足够或安装成本不合理，可直接否决新依赖；不因构想而集成全框架。原机工作已结束本项验证，后续不需 Owner 在电脑前操作。


## G02 Aider RepoMap 模型无关实测与当前取舍

真实备用接续于 2026-12-26 04:10（UTC+08）触发，本回合回读当前清单后在云端实际继续此前的 Aider 工作，不等 Owner 再发指令。一次平台定时唤醒实证，不等于 MCP Events 唤醒或常驻执行。

使用官方 PyPI `aider-chat==0.86.2` wheel SHA-256 64f6a0c66c9f4633ad9f479bca3e64ebcba02b9da03c6b604b74a44736b2416e（377009 字节），内含 LICENSE.txt、repomap.py Git blob 541bba6ef4a5385b8cf032201ec6e3f3e32a6ea6 与固定官方源码完全一致。仅安装 RepoMap 所需的隔离依赖，不安装完整模型依赖集、不启动 CLI。uv 首次因默认缓存目录只读失败；转专用缓存成功。首次实际调用发现 NetworkX PageRank 需要 NumPy/SciPy，补齐上游固定版本（numpy 1.26.4/scipy 1.15.3），并对齐三项新解析的传递依赖。运行环境只包含隔离必要包，实际无 litellm。以本地 UTF-8 字节/4 代理计数适配 main_model.token_count，非实际模型 token；Python 审计拒绝 socket.connect/getaddrinfo/subprocess/os.system，实际未触发，不据此声称 OS 隔离证明。原程序不改、零模型请求，原始工作源码不执行。

真实输入为 FR048 已保留的本地公开候选源码显式 7 文件副本（不是宣称与原 runner 字节必然一致）：
| 文件 | SHA-256 |
|---|---|
| short_receipt.py | 77ac45167f4ab6594e3c836e0c3573201aec0984320d7a35105a5a7bb3e295e3 |
| project-extension-v2.py | ac64b6b968811e6f7e273af6171914f0ed0771081d5153147bfd006b1d436a5e |
| validate_binding.py | 3f55d95535f2dad3d6c00d0d346cf4c45e5d92c510d7bb4af843e48d76531a91 |
| produce_and_sign.py | 79997e30e06111ae4d4c3e92bf21a4cc9b49dfa5a8a05a60650f97829d697149 |
| receive_and_index.mjs | 1d62dd8821b7ca9b2a3bef66cd26fd60c20eb216874236de586a39405adf8e2b |
| signer/standardwebhooks/webhooks.py | 966e7b54a517959b3648b9efef194397afe454ff39366d197b87895ebcb094e2 |
| signer/standardwebhooks/__init__.py | 7326e3fe236d0c33c8b9b60deb677aad6aa5549f8f90062610825296bf63b444 |

任务：定位已知生产者/验收绑定、签名事件、实际事务提交及重复动作边界。10 个固定文件内字面锚点（BASE_COMMIT、producer_exit_code、def envelope、def build、function derive、function handle、verifyWebhookRequest、BEGIN IMMEDIATE、db.exec('COMMIT')、artifact_writes）。同样的已知关键词/标识提供给两条路线；这是有先验精确术语的工程诊断，不是盲测或通用源码理解基准。

| 路线 | 实际输出字节 | 锚点命中 | 观察 |
|---|---:|---:|---|
| 已有 ripgrep 精确定位 | 2558 | 10/10 | 17 行，4 相关文件 |
| Aider RepoMap 800 代理预算 | 3297 | 5/10 | 实际运行约1049ms，包含额外 signer 文件；关键 top-level 断言/commit/写数遗漏 |
| RepoMap 1600 代理预算 | 7317 | 6/10 | 已有缓存的独立复跑约713ms；实际代理1830，不是硬上限，仍漏4锚点 |

两次 RepoMap 返回正常且无诊断；宽预算只恢复 envelope，仍漏 BASE_COMMIT、producer_exit_code、实际 db.exec('COMMIT')、artifact_writes。原有 grep 对已知术语检索更好，输出更小且无需新增17项依赖；Aider RepoMap 可作为未知符号/复杂跨文件探索的候选导航，不适合替代精确原证据检索。当前不上线、不新增依赖到北辰常规入口。两条时间条件不等价，无模型 Token/质量/端到端净增益结论。

当前真实目标：这一批七方向的模型无关能力试用与可复用入口已经充分限定归档；下一次有真实复杂代码导航、任务依赖或新技能需求时按清单优先使用已合格能力。没有可合理证明的额外收益就不为了维持轮次继续安装。原生鉴权/唤醒仍按 Owner 指示暂缓，保留日后合法恢复条件。
