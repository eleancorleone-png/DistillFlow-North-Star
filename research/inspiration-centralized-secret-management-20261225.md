# 灵感：Owner 手机端统一密钥管理
日期：2026-12-25
状态：INSPIRATION / UNVALIDATED；非 PRD、非实施授权。

## 需求
Owner 希望通过手机或网页集中录入、更新、撤销研发服务密钥，避免反复切换 Dot 专属 Windows 账户及 CMD 手动输入。首个实际场景为 OpenAI Secure MCP Tunnel，未来可扩展到模型及科研数据 API。目标是授权程序使用凭据，而非让模型读取全部明文。

## 成熟方案候选
优先评估 Bitwarden Secrets Manager、Infisical；其他候选 OpenBao、AWS Secrets Manager。不要自建保险库、加密系统或管理后台。Bitwarden 免费额度及 Infisical 免费限制需实施前重新核实。参考：https://bitwarden.com/products/secrets-manager/ 、https://bitwarden.com/help/secrets-manager-cli/ 、https://infisical.com/docs/ 、https://developers.openai.com/api/docs/guides/secure-mcp-tunnels 。
候选集成：网页保险库 → 受限机器身份 → 官方 CLI/SDK → 指定进程运行时注入（例如 bws run 与 CONTROL_PLANE_API_KEY，须核对实际版本及接口）。复用已有 DPAPI 合成验证（bcd1d0e62136f99b7a2471722a856a27ba9c9227）保护首次机器身份凭据的可能性；不视为真实集成已通过。

## 假设及验证
首次机器身份授权后，常规新增/更新密钥可由手机完成。使用合成密钥验证录入、最小授权、注入、更新、撤销、重启恢复、断网及失效行为；对照当前手工流程的人工操作、维护成本及可靠性。尚未执行实验。撤销保险库访问不等于撤销第三方已取出密钥；运行进程可能需重启。DPAPI 不防同一用户下恶意进程；机器令牌权限及子进程环境继承是独立风险。禁止把所有密钥注入同一通用进程，禁止通用明文读取工具。按服务隔离，最小权限，避免模型上下文、日志、仓库、普通工作区及无关子进程泄露。

## 决策边界
由 Dot 按实际价值自主评估、采用或放弃，不中断当前工作，不新增强制流程，不预设产品。真实密钥、长期机器授权、外部托管及费用需 Owner 确认。本归档不创建账户、不安装软件、不部署、不保存真实密钥、不修改 PRD 或工作流。
