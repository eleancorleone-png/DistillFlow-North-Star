# 研发环境的实际观察：Windows 原机与云端

2026-12-24。目标是选择真实可用的 North Star 工作环境，不预设单一宿主。

## 本次 Windows 观察

- 通过 OpenAI 官方原机连接实际连接 Windows，默认执行进程显示中完整性（medium mandatory level），未发现本次查询中的活动管理员组；不据此推断日常桌面账户或所有其他执行路径的权限。
- 平台标示执行沙箱为只读；PowerShell 7.7.0 为 ConstrainedLanguage。受限语言模式拒绝首次使用 .NET 身份方法与自定义对象的查询，改用正常系统只读命令取回结果。未提升权限或尝试绕过。
- 实际命令输出：git 2.56.1.windows.1、Python 3.11.9、Node v24.24.0、codex-cli 0.174.0。Codex CLI 帮助包含 exec、app-server、MCP 等入口；CLI 同时报告当前进程找不到 home，未验证登录或模型运行。
- OpenCode、Claude CLI、Docker、npm、Pi 未在当前命令路径发现；WSL 命令存在（不代表 Linux 发行版已可用）。ChatGPT 与 Codex 进程存在。
- 通过已连接的本地 Skill 接口实际读取官方 openai-docs Skill；官方 Codex 桌面只读项目列表调用成功，但未找到已有 North Star 本地工作区。未读取无关任务或私人文件；不把工具发现、列表调用或 CLI 版本当成本地 Work/Codex 已完成真实工程任务。
- 未写入原机、未更改账户或全局配置、未创建额外聊天、未调用模型。普通用户长期可写研发区仍未验证。

## 当前取舍

选用混合工作环境：云端负责已具备合法写入能力的工程工作和成熟 Harness 探索，Windows 原机用于实际 Windows 核查与可用的原生工具入口。后续若有真实需要，可利用官方本地 Work/Codex 独立工作区途径，另行核验普通权限、隔离目录持久读写和真实任务执行。不把本次只读验证冒充持久研发环境，也不要求为此重建传输基础设施。
