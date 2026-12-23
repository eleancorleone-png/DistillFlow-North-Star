# North Star 原机环境准备与 Plus 能力边界

2026-12-24。沿用已通过的原机独立 Codex 任务，不新建无关环境。

## 实际工程工作

在原机 native Codex 同一任务的后续独立回合，默认普通沙箱有效身份为 Medium、admin=false、无模拟。再次确认专属路径及既有测试标记。授权范围内创建 `work/opencode-state/` 下 home、config、data、cache、state、temp 和 `work/SETUP.md`，新普通进程核验通过；Dot 自己的只读原机连接实际核验六个路径均存在、原 marker 32 字节 SHA-256 不变、SETUP.md 摘要 `10E573D3D48921E6E08BB634AEF7529F40A298DF2A2BAEA7AF549C3444FAB6BC`。这是跨任务回合的持久目录配置证据。

普通沙箱实际 GitHub HTTPS 测试 curl 退出 7 / HTTP 000，未下载、未克隆。Dot 额外检查目标 repo .git 和 OpenCode 可执行文件均不存在。计划固定官方 [OpenCode v2.6.7 Windows x64](https://github.com/anomalyco/opencode/releases/tag/v2.6.7) 资产 `opencode-windows-x64.zip` 131273528 字节，SHA-256 `f0714eb89b2dc8390b75f1a739f7ac6bd1a873b046db6673672dd9d8d939f1c2`，属于未来验证的预期值，不代表下载成功。未授权或执行提权、无界联网、登录、额外模型调用或费用，保持 HOLD，待合法范围内的公开下载许可。

## Plus 支持的官方路线

[OpenAI Codex 官方功能对照表](https://learn.chatgpt.com/docs/pricing)明确将 SSH remote、MCP、Skills、Sandboxing and permission controls、cloud environments/setup scripts、Sites 标为 Plus 可用。故不需要因为这些 Codex 功能购买更高订阅；远程 Linux 主机自身的供应和费用另计，而且必须验证实际账号配置。原机 native Codex 已实际执行两个任务回合，提供当前有效访问的局部证据。

[Codex MCP 官方文档](https://learn.chatgpt.com/docs/extend/mcp)明确桌面、CLI、IDE 可在同一 Codex host 共享本地配置，也能使用项目范围的配置；本地 stdio 和远程 Streamable HTTP 均有官方入口。但 ChatGPT web 不读取本地 Codex 配置，连接原机不自动取得该工具权限。

[ChatGPT 自定义 MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)将完整的自定义远程 MCP server 连接列为 Business/Enterprise/Edu 产品能力。个人 Plus 不能被假定支持该入口。[Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)本身是正式私有 MCP 网络路径，但需要 Platform tunnel 权限与运行密钥；ChatGPT app 自身仍需合适的计划及许可。[Sites 私有服务隧道](https://help.openai.com/en/articles/20001606-connecting-chatgpt-sites-to-private-services-with-tunnels)目前明确面向符合条件的 Enterprise workspace，不是通过 Plus 的 Sites 间接获得私有网络授权。

仍有一个不同的合法候选：[ChatGPT Plugins 文档](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)确认 Sites 托管的自建插件可在任何 ChatGPT 计划创建，也可创建本地 MCP 插件（仅支持桌面执行）。这不是开放主机 shell 的授权，也没有证明云端 Dot 可直达桌面专用插件。可用具体且受限的项目文件核验或确定性程序工具，经过单独范围授权进行实际资格验证。若合法且有价值，使用官方受控、持久服务接口，而非为绕过产品边界构建任意命令中转。

## 决策

Plus 已足够建立官方 Codex 的远程开发主机与可配置工程环境；原机是已证可持久写入的候选。先取得实际公开依赖并安装到独立目录，再由真实使用需求决定远端主机。直接授权当前 Dot 的持久环境接口仍未证，不能基于计划功能表宣布成功。暂不升级计划、不购买服务器、不创建 API 密钥。
