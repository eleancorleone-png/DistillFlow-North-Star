# Deepnote Bearer-only read-only qualification — not run

2026-12-24 UTC+08. Prior official OAuth authorization UI reported no accessible workspace with MCP access enabled. This is a provider eligibility/configuration observation, not an authenticated API response. Later user requested API-key (Bearer) rather than OAuth, only GET /v2/me, MCP tools/list and MCP get_me, with private credential input and sanitized results.

- [Official REST API documentation](https://deepnote.com/docs/deepnote-api) states REST API availability is limited to Team and Enterprise plans and defines GET /v2/me. It therefore cannot be assumed available on Free.
- [Official MCP documentation](https://deepnote.com/docs/deepnote-mcp) supports Bearer-authenticated MCP and describes a secure token prompt in Codex, separately from OAuth in ChatGPT web.
- Current Dot connector tools did not expose a secure arbitrary bearer credential input or direct Deepnote connection. No alternative credential transfer was attempted. A Codex secure prompt would be a distinct host and would not establish Dot-native connectivity.

Status: HOLD_AUTH_INPUT_AND_PLAN_ELIGIBILITY. No API key received, no authenticated REST or MCP request, no tool enumeration or identity result, no accounts/projects or machines created, no additional fees. Actual account plan/access remains unverified; no HTTP error code is claimed. No credential, account identity, or private user data is included in this evidence.