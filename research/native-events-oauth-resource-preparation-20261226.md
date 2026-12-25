# North Star · Isolated OAuth resource preparation (2026-12-26)

Owner approved a free Auth0 preparation and one separate private Secure MCP Tunnel, not live subscription or publication. Owner completed provider account sign-in. Actual dashboard verified account Free $0 (25,000 users, 1,000 M2M tokens listed), with separate 22-day advanced-feature trial. No card or paid upgrade. Do not depend on trial/add-on features.

Created one custom API resource: **https://northstar-events-mcp.invalid/mcp**. This reserved-domain HTTPS URI is an intentionally non-routable stable identifier, NOT the actual MCP transport URL. Official [Tunnel architecture OAuth resource](https://github.com/openai/tunnel-client/blob/master/docs/architecture.md#choosing-a-stable-oauth-resource) explicitly supports an independent canonical HTTPS resource in protected resource metadata and exact audience registration; public exposure or tunnel URL not required. This avoids changing the identifier when local port or tunnel changes.

Actual provider settings read back:
- RS256, RFC 9068 token profile; max access lifetime 1800 seconds, implicit/hybrid 300 seconds (not intended for use);
- user consent not skipped; offline access disabled;
- user-delegated per-app authorization, client/M2M no apps allowed; third-party default unauthorized;
- only defined permission `events:pilot`, fixed synthetic Events pilot; no app grant, user credential, real token, client or subscription created yet.
- No open DCR enabled. No secrets or user/tenant identifiers archived.

Next: distinct private tunnel using Streamable HTTP (not stdio), canonical protected resource metadata, trusted actual issuer, verified public keys, exact issuer/audience/client/subject/scope and expiry. Use pre-registered public OAuth client+PKCE (or verified CIMD if supported), real callback URI from ChatGPT UI, Auth0 Resource Parameter Compatibility Profile within actual Free entitlement; no global default audience or arbitrary client scope. Get normal owner authorization at required credential/permission points. Original official local SDK Node webhook sender and protected store remain candidates. Native Site Events discovery remains established; actual subscription/wake still HOLD. No modification to prior tunnel or connected plugins.

Official [Auth for MCP](https://auth0.com/ai/docs/mcp/overview), [OpenAI authentication](https://developers.openai.com/plugins/build/auth).
