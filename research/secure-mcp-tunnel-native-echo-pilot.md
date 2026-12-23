# North Star — official Secure MCP Tunnel pilot

Date: 2026-12-24 (UTC+08). Status: PASS_SCOPED_NATIVE_SYNTHETIC_ECHO; persistent research tooling NOT_ESTABLISHED.

## Actual observations
- Owner personally created a tunnel in the OpenAI UI and authenticated a private custom plugin. A restricted runtime credential was placed directly into a private Railway environment, not sent in conversation or stored in this repository. Scope was requested as Tunnels Read + Use only; exact key permissions not independently read.
- Railway trial: isolated temporary sandbox, no public domain or private-network attachment, 10-minute idle deletion, no credential-bearing checkpoint. Remote shell default identity was UID 0; every experimental file write and executable invocation was expressly under the pre-existing unprivileged UID/GID 1000 with no-new-privs. Runtime secret presence checked as a boolean only.
- Official upstream tunnel-client v0.0.23, git 72a71696e39463b60e1b9a9eb87fe98d75c3aec1; release ZIP SHA256 efec9415c4a565f569d93cb535782428bf53d0ec9566afbb80a352e8525c192f independently checked in the isolated sandbox. Embedded stateless synthetic MCP stub, loopback-only listener, 480-second process bound. Local health and readiness each HTTP 200.
- Dot directly discovered three native plugin tools: echo(input), uppercase(input), server_info({}). One actual native echo call: input `NORTHSTAR-SYNTHETIC-20261224-062542-7F3A`, structured result `{"echoed":"NORTHSTAR-SYNTHETIC-20261224-062542-7F3A"}`, isError=false; exact equality=true. Native platform approval card was emitted; no automatic approval bypass. No delegated model, remote shell tool, financial data, external paid inference, or general filesystem exposure was involved.
- Railway billing snapshot after call: trial, no paid plan, recorded usage $0, bill $0, available credit $5. Later accounting may differ. Automatic cleanup scheduled for verification; not yet confirmed at this snapshot.

## Interpretation and limits
Direct Dot discovery, argument recognition, native read-only tool invocation and response through the official tunnel are demonstrated for one synthetic tool. This is not proof of subscription-wide availability, durable uptime, general command execution, private project access, automated approvals, identity isolation across accounts, or cost-free long-term hosting. No raw protocol trace was captured. Actual tool call is stronger than the transport readiness check alone.

## Next decision
Use bounded, permission-scoped tools over the verified route rather than exposing a general shell. Evaluate persistent storage, explicit per-tool authorization, revocation, restart recovery, resource metering and independent security review before extending capabilities. Keep the test temporary; no permanent service or paid plan authorized. Remove/revoke its dedicated runtime key after the pilot, never archive credentials or private identifiers.

Upstream: https://developers.openai.com/api/docs/guides/secure-mcp-tunnels ; https://github.com/openai/tunnel-client/releases/tag/v0.0.23
