# Agent Tincan v0.37.0 — cloud offline feasibility and safety assessment

**Disposition:** `PASS_SCOPED_OFFLINE_PROGRAM_AND_POLICY_PARSER`. Live native wake, real OAuth, and always-on relay deployment remain separately unverified by this assessment.

## Public sources and fixed version

- [Official stable release v0.37.0](https://github.com/mvanhorn/agent-tincan/releases/tag/v0.37.0), commit `1864819c398d8bea801268bb11cddeb4fa9ae960`, released 2026-12-24. MIT license, blob `301f4c4a80a8dde2165f322762c737f329abdfde`.
- Read the fixed [setup instructions](https://github.com/mvanhorn/agent-tincan/blob/1864819c398d8bea801268bb11cddeb4fa9ae960/site/agents.txt), [Go manifest](https://github.com/mvanhorn/agent-tincan/blob/1864819c398d8bea801268bb11cddeb4fa9ae960/go.mod), [ChatGPT adapter](https://github.com/mvanhorn/agent-tincan/blob/1864819c398d8bea801268bb11cddeb4fa9ae960/docs/adapters/chatgpt.md), [trust model](https://github.com/mvanhorn/agent-tincan/blob/1864819c398d8bea801268bb11cddeb4fa9ae960/docs/trust-model.md), [relay implementation](https://github.com/mvanhorn/agent-tincan/blob/1864819c398d8bea801268bb11cddeb4fa9ae960/internal/cli/relay.go) and [OAuth implementation](https://github.com/mvanhorn/agent-tincan/blob/1864819c398d8bea801268bb11cddeb4fa9ae960/internal/gateway/oauth.go).
- Go 1.27.5, MCP Go SDK 1.8.0, modernc SQLite 1.59.0, Tailscale 1.104.4. A suitable local Go compiler was not established; no source build, full upstream test suite, or pre-release executable was attempted.

## Actual scoped cloud evidence

Existing Linux x86_64 host; official static AMD64 release binary only, 45,338,784 bytes, SHA-256 `b151551220e8f781c1b9543f8d684d2f787c39d42909a9f8fbf4967d678a27e5`, exact match to [official release assets](https://github.com/mvanhorn/agent-tincan/releases/expanded_assets/v0.37.0). No system installation or PATH change.

Commands were executed with a cleared process environment, fresh empty test HOME/config/temp locations, bounded timeout, and restricted read-only/network execution:

| Command or test | Actual result |
| --- | --- |
| Official binary `version` | `0.37.0`, exit 0 |
| CLI and approval help | exit 0 |
| Built-in approval policy parser, valid synthetic candidate, explicit offline/current inputs | exit 0, valid, no live roster or room checking |
| Built-in parser, invalid conflicting synthetic rule | exit 1, rejected |
| Three synthetic policy files and isolated identity/config/temp files | policy hashes unchanged; identity/config/temp file count 0 before and after |

The policy parser is an offline syntax/effect check, not proof of live enforcement. It reported that adding an approval gate removes room and task-host eligibility. This is a design tradeoff for high-power agents; no policy was activated.

## Compatibility and boundaries

- Tincan provides a relay queue plus OAuth MCP gateway and SEP-3415 discovery, streaming, polling and signed webhook events. [OpenAI MCP Events](https://developers.openai.com/plugins/build/mcp-events) supports eligible cloud ChatGPT/Dot webhook subscriptions, not polling or streaming. An eligible target must independently establish its actual subscription and new-turn delivery; a relay acknowledgement alone does not prove wake.
- The upstream default gateway uses an independent Tailscale Funnel node. An authorized alternative TLS proxy is supported in source, but relay identity and durable hosting remain necessary. [Tailscale Funnel](https://tailscale.com/docs/features/tailscale-funnel) requires appropriate account and network policy. Existing Secure MCP Tunnel interoperability has not been established here.
- The relay's OAuth code uses its own DCR/PKCE and opaque bearer/rotating refresh credentials; it is not interchangeable with a separately restricted OAuth grant. No authorization, user approval, identity, or existing credential was transferred.
- The upstream default trust relationship treats joined teammate requests as owner-authorized, and the relay has access to message contents. Approval gates are not general information-flow isolation. The metadata-only event path and stored signing secrets have different protection boundaries from North Star's previous isolated DPAPI evidence.
- Hookdeck provides [event retry/replay](https://hookdeck.com/docs/events) and [asynchronous delivery](https://hookdeck.com/docs/hookdeck-basics); it is not a complete synchronous OAuth/MCP server or evidence of a target agent turn. No existing Hookdeck configuration was consulted or modified.
- A paused/on-demand host is not an established always-on relay. Windows native client support is experimental; separate WSL2/Linux compatibility testing is not claimed by this cloud receipt.
- MIT source is free; model use and hosting are separate. [Tailscale pricing](https://tailscale.com/pricing) and [Hookdeck pricing](https://hookdeck.com/pricing) include free tiers subject to limits. No account, fee, model call, or usage entitlement was established by this test.

## Provenance and safety limits

This public aggregate is a redacted summary of the local feasibility report (original SHA-256 `8eb29336a8ba4bed12cdace10d77b72fe6b757ccb196f3881c0e8b502bc15fc1`). Local paths have been parameterized and private host/account information excluded. This is an additive archive, not a new execution or a change to project authorization.

No relay startup, listener, Tailscale/Funnel configuration, live OAuth, external agent interaction, model call, real credentials, private data, paid service, or financial-project execution occurred. No binary, private home, or configuration contents are included. Native wake, live security and actual sustained operation remain HOLD pending their own evidence and approval.
