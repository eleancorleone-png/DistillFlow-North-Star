# Native Ubuntu Harness qualification — 2026-12-26

Purpose: resume NS-F09 using the legitimate ordinary-user local development environment, without extra model fees, credits, API keys or inference. These are infrastructure and session-state experiments, not model-quality or productivity claims.

## OpenCode
- Fixed official v2.6.7 release already identified in prior cloud evidence. Anonymous GitHub API metadata returned HTTP 403; the separately documented official release artifact URL was available and downloaded on the local machine. No authenticated API fallback.
- Archive SHA-256 `528ca8f31e1260ac12e3a1898227637fec5254fd0286f0b56dbe740b8ba87217`; extracted CLI SHA-256 `e92f7128630d206bd32ae5a8e9adfed106b1c97082ffdc591e742ae6a396d34f`. Both exact matches. CLI reported v2.6.7.
- Fresh isolated configuration and HOME, deny-all model providers, integrations, web search and tool calls. Official debug config confirmed the intended MCP server definition and the five deny policies. Both project and isolated global configurations returned `No MCP servers configured` from standalone MCP list. This is a real negative result; no claim of native tool interoperability.
- Official ACP v1 JSON-RPC directly initialized successfully, with loadSession capability=true. session/new returned -32603 `Internal error: No models are available` under deny-all provider policy. Sent only initialize and session/new; no prompt/inference and no session/load attempted. Installed/ACP handshake PASS, actual model session HOLD.

## Pi
- Official @earendil-works/pi-coding-agent version 1.12.0, MIT, Node >=22.19. Installed into its own local project with Node 24.24; no lifecycle scripts, no global install, no provider credentials.
- 121 dependency entries, all resolved to the official npm registry. Root package integrity `sha512-DI7YaoRnLoudJD1Foj+eN1aqTuXowMkM8Biix+IAstlSNPOMSdcESqQO8/YGLenf/JZOBzt5Cgc4FZs+ZANtXQ==` matched registry metadata. Lock SHA-256 `c9f867665afe549979ef31910fb0e7251fa8151825128eceba075345ef11d20c`. Actual CLI returned 1.12.0. Official npm audit returned zero known advisories across severity fields at check time; not proof of absence of vulnerabilities.
- **Actual use of upstream SessionManager without another model:** created one clearly labeled synthetic-user protocol fixture bound to the real local package-lock hash, stored a custom evidence entry and a model-visible accepted next-action message, then branched to a counterexample. Five entries persisted. A separate Node process reopened the exact saved session, matched the real lock hash and session ID, recovered the accepted task branch by entry ID, excluded the counterexample from active context while retaining it in the tree, excluded private-to-session structured evidence from model-visible context, and recovered the branch label. No assistant response or model inference fabricated.
- Output: `{"created":true,"entries":5,"modelRequests":0}`; `{"restored":true,"hashMatched":true,"acceptedBranchOnly":true,"metadataHiddenFromModelContext":true,"alternativeRetained":true,"modelRequests":0}`.
- This is **scoped deterministic persistence and context projection**, not automatic integration into Dot's native context, cross-machine transition, multi-writer durability, actual model usage or G2.

## Next useful action
The local GPU was visible to Ubuntu; RTX 4060 Ti 8 GiB with about 3.9 GiB free at inspection, 14 GiB available host RAM. This is enough to evaluate small local quantized models subject to suitability/memory/license; no weights downloaded and no actual model launched. Consider a bounded local-model Harness experiment (explicit approval for real inference if needed) or continued official subscription integration when authorized. Do not route unrelated private inputs to external providers. Preserve the observed OpenCode negative instead of manufacturing a session.

References: [OpenCode ACP](https://opencode.ai/docs/cli/acp/), [OpenCode policies](https://opencode.ai/docs/policies/), [Pi repository](https://github.com/earendil-works/pi), [ACP protocol](https://agentclientprotocol.com/protocol/v1/overview).
