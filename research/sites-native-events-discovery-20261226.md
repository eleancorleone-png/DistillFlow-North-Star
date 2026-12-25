# North Star · Private Sites native MCP Events discovery (2026-12-26)

Status: **GO_SCOPED_NATIVE_DISCOVERY / SUBSCRIPTION_AND_WAKE_HOLD**.

## Scope and actual results
A single owner-authorized, owner-only synthetic Site, separate from all previous CAR and other deployments. No subscription implementation: events/subscribe and events/unsubscribe unconditionally rejected; no callbacks, signing secrets, data stores, real project data, or external network calls in Worker logic. Owner-only access verified before publication (custom allowlist one, zero groups/external visitors), after publication still custom one. Standard Sites deployment succeeded, has_mcp=true; MCP endpoint and OAuth resource and plugin were provisioned. Private identifiers and URL omitted here.

Local ESM checks (7/7): discover advertises Events; events/list without principal rejected; authenticated event list gives fixed event; subscribe and unsubscribe refused; authenticated synthetic read; unauthenticated synthetic read rejected. This was an isolated local mock of gateway identity, not authentication proof.

After the user restarted ChatGPT, the current native Dot tool discovery **actually exposed three tools**:
- read_discovery_fixture (empty args).
- subscribe_to_events (exact event literal `northstar.synthetic.completed`, params fixture literal `ns-events-discovery-v1`).
- update_subscription (same event schema).

These native platform capabilities and exact schema are evidence that the owner-private Site's Events definition reached the platform; no subscription tool was invoked. A single real native read returned:
```json
{"fixture":"ns-events-discovery-v1","authenticated":true,"subscriptions":false,"callbacks":false}
```
Worker log query returned zero events at observation time; no independent runtime request timestamps were available. Do not infer specific server discovery invocation or principal-header contents beyond the observed receipt. No real subscription, callback challenge, webhook acceptance, new turn or follow-up action.

## Interpretation and next step
Native Events discovery is now established for this Dot/private Sites path. The original local Tunnel has no separately established MCP provider authentication principal; no need to build a new OAuth provider solely to discover Events. Actual delivery remains separately gated on official callback validation at connection time public DNS/address, verified TLS hostname/no redirects, protected subscription secret lifecycle, one finite tenant-bound event, and owner approval. Cloudflare Worker is HTTP-only; do not assume native Node SDK sender works there or weaken callback validation. A future receipt must distinguish webhook acceptance, identifiable new target turn, event-bound action, independently read-back result, and revocation. No ordinary Chat/Instant/Work or cost claim.

Official [MCP Events](https://developers.openai.com/plugins/build/mcp-events); actual local standard sender qualification and protected store record remain separate.
