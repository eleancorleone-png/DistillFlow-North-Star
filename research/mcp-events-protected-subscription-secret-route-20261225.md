# 北辰 · MCP Events 订阅凭据保管路线（2026-12-25）

## 实际问题
固定 [跨进程订阅回执](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/69f7304493d559ec7b1d3f0c76e6b7b6c6db74e5/research/mcp-events-persistent-subscription-serial-assets-20261225.json)：SQLite 空表在原始页仍可检测到合成密钥。禁止把真实密钥放进该明文存储。原生订阅签名密钥由平台在订阅时提供，与以往 Owner 手工输入的接入令牌并非同一类凭据。

## 独立研究与当前状态
- [OpenAI 官方 Events](https://developers.openai.com/plugins/build/mcp-events#manage-subscriptions)：授予租期内应跨重启保留订阅；刷新可能更换密钥，撤销/过期停止交付。短时内存试验可限定于单进程合成或获批准真实有限试验，但不证明跨重启持久性；进程退出不是平台确认取消。若异常退出保留 HOLD，停止新订阅，实际确认结束。
- 首选专属普通 Windows 账户的 [Credential Manager](https://learn.microsoft.com/windows/win32/api/wincred/ns-wincred-credentialw) 与 [资格接口](https://learn.microsoft.com/windows/win32/api/wincred/nf-wincred-credgetsessiontypes)，generic 仅同账户同机器留存；可选 [用户范围 DPAPI](https://learn.microsoft.com/windows/win32/api/dpapi/nf-dpapi-cryptprotectdata) 将密文交由普通存储，不用机器范围（跨用户风险）。二者均不能证明抵御同账户恶意进程或管理员。
- Linux [Secret Service](https://specifications.freedesktop.org/secret-service/latest/description.html) / [Python keyring](https://keyring.readthedocs.io/en/stable/) 需要用户会话、backend 与解锁条件；原机 WSL2 实际 backend 未验证，不采用提升权限 workaround。云端只读工具发现 busctl/kwallet-query，未发现 secret-tool、keyctl 和 Python keyring/secretstorage/jeepney；不访问已有真实钱包，工具存在不等于安全后端可用。
- [Bitwarden Secrets Manager Free](https://bitwarden.com/help/secrets-manager-plans/) 是跨宿主候选，旧机器令牌试点并未证明安全 bootstrap；不把平台动态签名密钥转给第三方或重走历史失败路径，实际凭据与服务另获授权。
- [SQLite secure_delete](https://sqlite.org/pragma.html#pragma_secure_delete) 只能减少某些残留，不能替代 WAL、备份、journal 与受保护密钥生命周期。

## 选定下一实质动作与边界
专属原机尚离线；现有 Railway 项目只读核实两个环境均无服务，不自动部署。原机正常重连后优先在普通账户隔离测试区做全合成 Credential Manager/用户范围 DPAPI 资格试验：创建 → 独立新进程签名且不输出秘密 → 缺失引用/错误身份拒绝 → 过期及撤销 → 对候选自身的 SQLite、WAL、日志及输出做已知 dummy 匹配检查。仅回执状态及签名核验，不读取已有真实凭据。选择真实私有插件/短租期订阅前另行授权、安全复审、核对实际宿主。不要将内存试点、2xx、局部兼容或安全存储等同于原生自动唤醒。

本记录是独立公开文档调查及有限本地工具发现，不声称操作系统凭据存储已实测成功或部署任何服务。

补充成熟实现审查：Python keyring 的 Windows backend [公开源码](https://github.com/jaraco/keyring/blob/main/keyring/backends/Windows.py) 本次固定 blob `110075b2b3ccc6859d8d6e4282b14e48e4f36aac` 默认 enterprise persistence，不能把默认设置当成仅本机；按明确 LOCAL_MACHINE 契约选择。node-keytar 原项目已归档，不新增。WSL interop 继承启动用户权限，不能以此放宽权限；优先让当前工具在专属普通 Windows 账户内完成秘密存储与签名；不把明文传入 WSL 或模型。
