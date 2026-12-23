# 原生 CAR 工具调用：一次只读验证

2026-12-24。Owner 明确要求由 Dot 主控直接发现、辨识参数、调用一次已安装 CAR 的无副作用只读接口；无 Codex/Work/子 Agent 中转，禁止修改 CAR 数据、权限或配置以及额外付费模型调用。

## 实际发生

直接发现已安装 CAR 回执归档私有测试插件的工具说明和 schema，选用 `read_synthetic_archive({})`，其说明明确只读核对已封存合成回执及 SHA-256，不补写。仅一次调用；工具返回结构化结果，无错误。

公开安全的真实回执投影：

```json
{
  "standard_vector_check": true,
  "byte_count": 124,
  "hex_exact": true,
  "sha256": "09e7ba6d4750f8a77de709f1b079cb77e089bc83cfcca3363257e9c61fcdab59",
  "hash_match": true,
  "operation": "archive_readback",
  "inserted": false,
  "scope": "synthetic_same_host_only",
  "independent_custody": false,
  "task_closed": false
}
```

返回的原始合成文本为 124 字节，独立按字节重建十六进制并计算 SHA-256，与归档字节、原文摘要、归档摘要、映射摘要一致。计算实现同时通过标准 abc SHA-256 对照向量。原始 CAR 回执来自 Owner-only 站点；不将私有原文、内部身份、OAuth resource 或私有连接 URL 上传公开仓库。现有工具原始回执保留在当前授权私聊/执行记录。

## 协议证据（与调用结果独立）

通过已有 Sites 只读元数据定位同名 CAR 回执归档私有测试 Site，再读取其当前发布的 MCP connection 信息。实际存在 `mcp_url`、`oauth_resource`、`plugin_id` 三个字段；同名 Site 的当前 publication 具有明确 MCP 连接元数据。这与 [官方 Sites-hosted MCP 插件工作方式](https://learn.chatgpt.com/docs/extend/mcp) 相符，构成 CAR 作为 MCP 插件接入的独立配置证据。没有读取或输出私有端点值、令牌、凭据或认证材料。

**已证实**：Dot 自身看见已安装 CAR 工具及其参数 schema、直接发出一个工具请求、接收并核验结果；CAR 的对应 Sites 发布具有 MCP 连接元数据。

**未证实**：宿主内部 tool discovery 的原始 `tools/list`、`tools/call` JSON-RPC 流量、具体协议版本与传输层、直接挂载任意自建远程 MCP endpoint、对任意专属主机通用命令能力、独立证据保管或正式验收。插件命名或一次成功都不能独自证明这些事实。

## 技术判断

当前 Dot 通过获准插件直接调用确定性程序的路径已具备真实证据，不必由另一个模型代为转发。它是连接持久化实验室的有价值候选：未来可用经过授权、身份绑定、审计且作用域小的工具连接真实资源。但此次仅是既有 Sites-hosted 私有 CAR 的读取；Plus 对任意远程自建 MCP 的限制和实验室端认证仍需单独核实。不建设新基础设施，不开启通用命令代理，不改变权限或数据。
