# OpenCode：首次实际宿主试用

日期：2026-12-24（UTC+08）。目标：不自建 Harness，先确认候选成熟工具能否在北辰当前云端工作环境中启动、建立会话并恢复。不是增强效果验收。

## 实际结果

- 环境：Linux x86_64，独立临时工作目录、空白配置/数据/缓存目录，显式环境变量白名单，不登录、不传入任何用户凭据或旧项目内容。保持原平台沙箱；不将临时目录等同于 OS 级隔离。
- 官方 [OpenCode v2.6.7](https://github.com/anomalyco/opencode/releases/tag/v2.6.7) 发布资产 opencode-linux-x64.tar.gz，129,773,307 字节，SHA-256 `528ca8f31e1260ac12e3a1898227637fec5254fd0286f0b56dbe740b8ba87217` 与官方 release API 公布值匹配；仅在临时目录解包。
- `--version` 实际输出 `opencode v2.6.7`；`acp --help` 正常。
- 以 [官方 ACP](https://opencode.ai/docs/cli/acp/) 的 stdin/stdout JSON-RPC 方式试用。首次把请求与 EOF 一起送入，进程零输出退出，不能判定协议可用。修正客户端保持 stdin 打开直至响应（不是修补上游二进制），实际 `initialize` 返回协议版本 1、OpenCode 2.6.7、loadSession=true，支持会话列表/恢复/分叉等能力；这只是能力声明，不代表全部已测试。

随后启动新 ACP 进程并实际调用：

```text
first_initialize 1
session_created True error None
new_result_fields ['sessionId', 'configOptions']
first_exit 0
second_initialize 1
session_list_total 1 same_session_found True error None
same_session_load_accepted True error None
second_exit 0
methods ['initialize', 'session/new', 'initialize', 'session/list', 'session/load']
```

同一个无正文的空白会话在首次进程退出后，被第二个 OpenCode 进程发现并重新加载。两次均正常退出。未发送 session/prompt、authenticate 或真实项目资料，不发起模型推理调用；没有观察网络逐请求/计费遥测，不声称全程网络隔离或证明外部费用。

## 这意味着什么

OpenCode 已成为一个在本云端实际可启动、能用标准协议控制且有初步空白会话持久化证据的外部候选。不需要北辰自行实现一个会话管理系统。

尚未证明：实际模型权限与费用、项目状态或有正文的会话恢复、工具调用、隔离安全、跨宿主迁移、长期稳定性或真实生产力收益。官方[权限说明](https://opencode.ai/docs/permissions/)也提醒外部目录默认不拦截所有读写，正式使用需要按任务核实权限和宿主隔离。当前不把该候选接入任何私有工程，不训练、不发布二进制，不默认选用具体模型。

下一步由真实任务决定：优先选可以在现有授权内实际完成的任务；如果外部 Harness 确实需要新的模型授权或预算，则向 Owner 说明最小所需授权，其他原生工作照常。不要把反复测试空会话当作研发进展。
