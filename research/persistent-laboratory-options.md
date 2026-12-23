# North Star 专属实验室：实际权限与持久计算环境的选择

2026-12-24。目标不是消除安全机制，而是让主控模型尽可能直接使用稳定的计算与文件能力，减少新环境配置和不必要的模型中转。

## 首先区分三个问题

1. **持久计算环境**：安装工具、代码、实验数据及合法会话状态能够保留。
2. **可执行权限**：谁以什么身份在哪些目录执行读写、安装及网络操作。
3. **模型入口**：当前 Dot 能否自行调用这些能力，还是必须由另一个 Work/Codex 模型执行。拥有服务器不等于自动获得第三项。

实际证据：原机普通权限本地 Codex 已成功创建独立测试文件，并由另一普通进程及 Dot 主控只读连接核验。又在另一个用户交互回合重新连接原机，实际读回同一 32 字节文件，SHA-256 仍为 `EB00EC813D889D99195F75089AF2765A09C5A815B23144311C2322A31F6E858E`。这增加了跨回合文件持久性的证据，但没有测试原机重启或 Dot 直接写入。原机 WSL 命令存在，默认只读连接查询 status 和 distro 返回 Wsl/E_ACCESSDENIED；不可据此认为 WSL 未安装或已可用。硬件 CIM 查询也被拒绝；不提升权限。可见磁盘有剩余容量，不据此推荐精确 VM 规格。

## 官方路径与适用性

| 路径 | 实际与文档支持 | 边界和决定 |
|---|---|---|
| Dot 自有云计算机 | [官方电脑与插件](https://learn.chatgpt.com/docs/dots/computers-and-apps)称可在使用期间保留状态；本次云端执行器换代后安装和进程丢失 | 不能保证工作区永久存续。使用可重复的已验证依赖与 Git 持久工件，暂不作为长期密钥或唯一实验状态保管处。 |
| 官方原机权限 | [连接电脑](https://learn.chatgpt.com/docs/dots/computers-and-apps)及[权限模式](https://learn.chatgpt.com/docs/permission-modes)、[权限配置](https://learn.chatgpt.com/docs/permissions)支持本地工作区写入和按需审查，可配置窄的文件/网络边界 | 文档没有证明本个人 Dot 主对话的只读连接可以用相同 Codex 权限选择器改成可写。已核验官方本地 Codex任务可写，Dot 主控可独立读取；不把子任务权限冒称自己的权限。 |
| 官方 Codex Cloud 保存环境 | [Cloud Environments](https://learn.chatgpt.com/docs/environments/cloud-environments)支持仓库、安装启动脚本、依赖缓存，已有任务可保留文件与工具 | 适合构建标准可复现环境，不等于 Dot 主控挂载可写永久存储；仍通过 Codex 任务。 |
| 原机独立 WSL2 或 Linux 虚拟机 | [WSL安装](https://learn.microsoft.com/windows/wsl/install)、[Hyper-V](https://learn.microsoft.com/windows-server/virtualization/hyper-v/get-started/install-hyper-v)支持长期 Linux 开发环境；WSL2 配置较轻，独立 VM 隔离可更明确 | 启用或创建可能需要用户系统权限、硬件和重启；真实 WSL/VM 状态待核实。不挂载个人目录、不给主机管理员权限，不未经许可改变系统。 |
| 持续在线独立 Linux Dev Box | [OpenAI Remote connections](https://learn.chatgpt.com/docs/remote-connections)和[官方 dev box](https://learn.chatgpt.com/docs/environments/dev-box)支持桌面通过 SSH 连接持久开发主机。安装工具、仓库、Skills 与 MCP；无需公开 app-server。 | 比原机不常开时的 WSL 更符合全天持续状态需求。文档证明 Codex SSH 宿主，不证明 Dot 主控可直接连通任意 SSH 主机。没有明确直接入口前不租服务器，不估算未核实价格。 |
| 正式 MCP 连接与 Secure MCP Tunnel | [OpenAI Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)通过向外 HTTPS 建立正式私有工具连接，不需开放入站端口；[MCP授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)要求服务端身份绑定、令牌验证等。 | 有机会让当前 Dot 直接调用无需第二模型的程序化实验工具，但端点、平台组织权限、应用计划和授权分别核实。[ChatGPT 自定义 MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)全文说明完整自定义 MCP 支持主要面向 Business/Enterprise/Edu；个人账号 Sites 插件另有入口，不可假定普通 Plus 支持任意远程自建 MCP。Tunnel 本身不改变产品权限；避免建立无界远程命令代理。 |
| 自托管 OpenAI API sandbox | [官方 self-hosted sandbox](https://developers.openai.com/api/docs/guides/agents-api/environments/self-hosted)可在自己的机器、容器中运行模型请求所需执行器 | API 入口、授权及计费另行确认，不是把同一个 Dot 的身份与记忆搬过去。暂不需要新增付费或重建模型。 |

## 技术决策

立即：利用已经实际成立的原机本地工作区和 Dot 独立读回能力，把原机当作稳定的候选研发主机；已有任务在实际需求时继续，无需反复配置。

下一步的真正研究目标是 **当前 Dot 主控能否直接调用专属持久环境的获准程序能力**。优先确认个人账号可用的官方私有工具连接入口、允许的执行/授权范围，再择适当的目标主机。首个检查只验证固定文件/确定性计算等最小工具能力，不开放通用无界 shell，不公开监听端口，不向连接提供个人凭据、旧仓库或主机管理员访问。通过后按照真实研发需求逐步增加经授权且受限的能力。未验证入口前，额外算力不会自动解决问题。

如果需要全天连续运行且原机不常在线，再为专属 Linux 主机提出具体可审查方案与预算；若本机足够且能常开，则在明确系统授权后评估 WSL2 或独立 VM。保持普通研发用户、专属目录、必要工具网络、可恢复数据和审批边界，而不是要求无限权限或将项目置于宿主用户全部资料可访问的环境。
