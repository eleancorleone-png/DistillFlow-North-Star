# Native continuation: official TypeScript MCP Events SDK 2.6.0 local qualification

Status **PASS_LOCAL_SYNTHETIC_SDK_ONLY / HOLD_OPENAI_WIRE_COMPATIBILITY**. 2026-12-25. [Exact source, dependency lock, audit and actual receipt](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/076b7c351445adf3c810b782afd3b135c1543044/research/mcp-events-sdk26-synthetic-assets-20261225.json).

## What actually ran
Official SDK packages `@modelcontextprotocol/server@2.6.0` and `@modelcontextprotocol/client@2.6.0`, official immutable GitHub release commit fae78de, Apache-2.0; locked ordinary cloud Node 24.24.0, 15 registry packages. npm audit reported zero known findings at that time. Cold review noted the test uses transitive zod 4.6.7 directly; declare it as an explicit dependency before reuse rather than rely on transitive layout. [SDK event implementation PR](https://github.com/modelcontextprotocol/typescript-sdk/pull/3209), [SDK releases](https://github.com/modelcontextprotocol/typescript-sdk/releases), [OpenAI MCP Events](https://developers.openai.com/plugins/build/mcp-events).

Two actual successful standalone runs, exit 0, no network listeners or real callback/subscription. Official SDK client/server with injected Web-standard Request/Response in-memory transport, deterministic dummy key and reserved .invalid endpoints. Global fetch was fail-closed, receipt records zero blocked fetch attempts; no separate OS network isolation or network monitor proven. Actual:
- Modern server/discover, event discovery/subscribe and challenge verification 200; finite future TTL, synthetic principal/filter match.
- Wrong filter no delivery; valid signed delivery 200; incorrect signature 401; correctly signed stale (601s) request 400.
- Duplicate POST200 but SDK consumer dedup; distinct event referring to same fixed synthetic result resulted in two read-only tool calls and exactly one SQLite UNIQUE claim for that result.
- Unsubscribe200, removed subscription; zero new deliveries; old receipt replay response503. Standalone signature verifier can still verify old event against retained dummy key; authenticity is not authorization.
- SHA source ab9bd2a77cfdbb72b7ec535d3fc7dda673d457d1e523075fa41c7c6d3a617d42; lock 514397880f5ac7f18c98b04fbfeb6918b18d61b86a39afa469d388dfbc61e1b0; receipt b4081b9907151095a9a0e5a3316f328bb2b84738635f45f78919209a74f60b56. Independent reader rechecked exact files, lock integrities, installed published package versions, audit output and synthetic result digest.

## Actual compatibility blockers
Official SDK uses modern `capabilities.extensions["io.modelcontextprotocol/events"]`, not top-level `events:{}` required by the cited OpenAI guide; legacy initialize did not advertise it. SDK's actual `webhook-id` and body `eventId` differed, while OpenAI guide explicitly requires equality. No assumption ChatGPT tolerates either divergence. Need verify wire contract or a mature compatible adapter before any true authorized native subscription. Hookdeck's public implementation documents both header modes; vendor self-report is not native validation.

## Limits and next action
InMemoryWebhookSubscriptionStore and SQLite :memory: demonstrate local one-process behavior, not durable subscription storage, post-exit wake or durable exactly-once action. The recorded action was a transaction claim, **not execution of the next actual task**. Actual expiry/renewal and multi-user auth; persistent secret lifecycle; real HTTPS callback validation and SSRF/retry/rate/batching; actual plugin discovery, unique native turn and real next action remain unverified. The user has not authorized a new persistent service or real callback/subscription. 

A separate, already dispatched real task validates durable SQLite reconciliation across independent cloud processes with a fixed actual synthetic FR044 result, still without real callback or secret. Another seat compares official wire compatibility and existing mature source. Do not new-build a generalized event server to erase an incompatibility, and never infer an event received equals completed work.
