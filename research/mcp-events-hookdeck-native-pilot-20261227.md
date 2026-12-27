# Hosted Hookdeck native MCP Events pilot — 2026-12-27

**Verdict: PASS_SCOPED_NATIVE_EVENT_TRIGGER_AND_EFFECT; idle-host recovery and long-term reliability NOT_RUN.**

Owner authorized one free isolated project, limited read/write OAuth, a synthetic-only event and cleanup. Prefer mature hosted path; retain self-built evidence without further low-value protocol expansion.

## Actual observed sequence (UTC)
- Hookdeck official ChatGPT plugin connected to a newly created dedicated Event Gateway project only, read/write, shortest displayed OAuth lifetime 7 days. Account plan page later showed Developer Free as Current plan, no overage, 10k events/month; no payment method requested/added or paid plan selected.
- The Dot tool inventory actually exposed the official provider's native `subscribe_to_events` and `update_subscription` plus project/read/write tools. Initial authenticated inventory: 1 project, 0 exposed sources, 0 subscriptions; generic source setup first rejected an unsupported type and no source was created. Corrected documented generic source creation succeeded. No real provider webhooks, private project data, or financial accounts.
- Platform native subscription task created, enabled and condition-watch; source readback confirmed exactly one active matching subscription with exact synthetic-body filter. Source was not published to a real project.
- A single outbound HTTPS POST with synthetic marker and integer values was sent to the dedicated source, HTTP 200. Source recorded one request. At 09:20:05.168 the Hookdeck event timestamp was recorded, and platform notification received_at_utc 09:20:05.531 carried family mcp_server/event, precise normalized source/payload plus synthetic correlation. Native automation last_run_time 09:20:11.613995, exact ID/context version matched readback; no manual task restart.
- Actual downstream effect after event notification: fetched fixed public North Star commit b68cc540aec1fc147b513736ea21c3e966e80885 file research/mcp-events-20261227-original-offline-composition.md using GitHub, independently matched blob 06300b52afefcb0145e24971ae74b344756f405a and the prior offline/HOLD statement; computed 123×456=56088. Request correlation matched the unique source marker. User-facing result reported at 09:20:43 UTC. Gateway event lookup independently observed exactly one event, SUCCESSFUL, attempts=1, response_status=200.
- Actual closure: native task paused (`is_enabled=false`), provider list_subscriptions count=0, source hidden (exposed=false). Dashboard displayed one successful event, connection deleted. Account Keys & Sessions page showed the exact ChatGPT MCP session only for the pilot project; revoked it and verified the session was absent and Revoke all disabled, browser login still present. Project and limited evidence retained; no real projects modified.
- No URL, credentials, private account or task identifiers or raw external project data reproduced in this public archive. The user may inspect the private original activity.

## Scope and decision
Separate producer emission, provider receipt, callback delivery, platform event notification, scheduled run, actual work effect and cleanup. All were observed once, not inferred from HTTP 200. The main Dot was still in an active conversation when the notification arrived; this does NOT establish waking a fully idle/suspended Dot, low-latency SLA, exact-once, automatic replay or production readiness. Platform normalization carried synthetic data in this run; other runs may not. Hookdeck itself documents its hosted ChatGPT end-to-end testing for Work chats, not a guaranteed Dot SLA. Community observed successes with delay and failures despite 2xx; OpenAI support noted a past outage may have affected the reported failure. Do not generalize to all accounts.

Next: candidate is now preferred for a separately authorized idle-host one-shot test. Reuse only a lawful scoped free project, make a unique synthetic task with bounded lifetime and independent downstream effect; no permanent deployment or autonomous loop solely from this result. Maintain current DF-FR safe boundaries and scheduled backup independently until real reliability evidence.

Sources actually reviewed:
- https://hookdeck.com/docs/mcp-events
- https://hookdeck.com/docs/mcp
- https://hookdeck.com/docs/use-cases/ai-agents/quickstart
- https://github.com/hookdeck/mcp-events-bridge
- https://hookdeck.com/pricing
- https://community.openai.com/t/mcp-events-verified-subscription-and-webhook-http-200-but-dot-task-never-runs/1404198
- https://developers.openai.com/plugins/build/mcp-events
