# SIWC-001 · actual one-request result (2026-12-26)

Status: **GO_SCOPED_SUBSCRIPTION_LOW / INSTANT_NOT_LISTED / METERING_UNKNOWN**.

User completed official local OAuth on qualified ordinary Windows host after local SDK/DPAPI qualification; actual sanitized outcome connected, sharing=true. Three read-only catalog observations (first SDK projection, second configuration output truncated, third compact complete) via documented OAuth GET /v1/models. Visible account-specific model list:

| Model | Supported reasoning levels | Catalog default |
|---|---|---|
| gpt-6.3-astra | low, medium, high, xhigh, max, ultra, persistent | low |
| gpt-6.2-astra | low, medium, high, xhigh, max, ultra | low |
| gpt-6.2-sol | low, medium, high, xhigh, max, ultra | low |
| gpt-6.1-terra | low, medium, high, xhigh, max, ultra | low |
| gpt-6.1-sol | low, medium, high, xhigh, max, ultra | low |
| gpt-6-astra | low, medium, high, xhigh, max, ultra | low |
| gpt-6-sol | low, medium, high, xhigh, max, ultra | medium |
| gpt-6-luna | low, medium, high, xhigh, max | medium |
| gpt-5.6-luna | low, medium, high, xhigh, max | medium |

All nine catalog entries reported supported_in_api=true. No visible Instant slug or none/minimal reasoning level. This is a snapshot of one consenting account, not a platform-wide guarantee. Official [reasoning docs](https://developers.openai.com/api/docs/guides/reasoning) explicitly distinguish Sol from none.

## Single actual inference

Pinned official SIWC SDK (see previous local qualification). Narrow local request wrapper added the documented public Responses API `reasoning.effort=low` to SDK-generated request; verified exact model and fixed prompt, stream=true, store=false, no tools/background, one-use durable attempt marker. No paid Platform API key, no credits purchase, no hidden endpoints or auth token export. Exactly one recorded outbound inference attempt (no retries), requested gpt-6.2-sol, user message "Say exactly: OK.". SDK returned exact output **OK.**, without error. SDK source only returns output after response.completed, thus actual successful response observed. No inference at another model or effort.

Actual tool output:
```json
{"status":"REQUEST_SENT_ONCE","model":"gpt-6.2-sol","reasoningEffort":"low","attempt":1}
{"status":"HOLD","attempts":1,"requestedModel":"gpt-6.2-sol","requestedReasoningEffort":"low","output":"OK.","terminal":{"status":"RECEIPT_PARSE_HOLD"},"errorCode":null,"auth":"official subscription OAuth","apiKeyUsed":false,"rawTerminalLocalOnly":true}
```

The clone-based receipt observer set a terminal object in memory but did not successfully save it; separate actual local readback returned ORIGINAL_TERMINAL_FILE_NOT_FOUND. The boolean above was therefore not proof of a saved raw terminal. Effective server-echoed model/effort, token counts and raw completed event remain UNKNOWN. No repeated call to repair missing evidence. Before/after private account counters rounded to same percentages, credit balance unchanged at zero, five-hour reset timer became active; exact incremental charge cannot be derived. User-specific quota values retained only in private conversation; no public account identifiers or credentials.

For future authorized trial, capture terminal fields inline within the official SDK's existing event iteration, before it closes the stream, instead of cloning the body and attempting delayed save. A fresh trial requires its own scope; the one-request authorization is consumed. No claim of native ChatGPT Instant eligibility, free/unmetered use, parallel model capacity, cross-host autonomy, or G2.

References: [SIWC public endpoint](https://developers.openai.com/siwc/token-sharing-open-source/models-and-inference), [pinned SDK response source](https://github.com/openai/sign-in-with-chatgpt-devkit/blob/0a36fefeb913055c8c7a1a29b63d82b96b2e841a/packages/local/src/responses.ts).