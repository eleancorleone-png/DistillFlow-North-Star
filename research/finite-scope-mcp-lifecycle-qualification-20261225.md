# Finite-duration local MCP preparation — 2026-12-25

## Decision
Keep the three-backend aggregate as a local research tool. Do not simply expose its generic proxy remotely: the installed FastMCP 4.2.11 provider source installs default forwarding handlers for roots, sampling, and elicitation; the installed MCP 2.4.1 stdio transport merges its default inherited environment with overrides. A visible-tool allowlist is not a complete boundary. Explicit methods with fixed inputs are a simpler first remote candidate. No real credential, tunnel, scheduled task, paid model call, or desktop capture used in this round.

## Windows lifecycle experiment
Under the dedicated non-administrator account, reused pywin32 and native Windows Job Objects. Child created suspended, assigned before resume; no breakaway flags; kill-on-last-job-handle-close and four-process limit. Two fixed synthetic cases in new directories: (1) expiry, supervisor exit 0, worker and child process handles both signaled; (2) abrupt supervisor termination, exit 1, worker and child both signaled. Both confirmed synthetic secret absent from worker environment. No service registered.
- Initial experiment: missing readiness record, exit 1.
- Diagnostic experiment: actual pywin32 binding rejected `CreateJobObject(None,None)` (TypeError: None is not a valid string in this context).
- Corrected experiment used unique Local job name and base Python executable with the already installed package directory, avoiding a venv redirector identity ambiguity. Both cases PASS_SCOPED.
- Limit: local fixed Windows process tree only. No proof of atomic creation against supervisor death before job assignment, WSL guest process cleanup, browser subprocess compatibility, real tunnel resize/timeouts, account logoff, restart, or same-user malicious process isolation. No claim that Job Objects confine filesystem/network access.

## Fixed three-tool local MCP candidate
Reused FastMCP, official filesystem MCP and established bounded WSL job backend. Explicit tools only, no generic proxy forwarding, no supplied command/path/URL:
- read_fixture: actual fixed synthetic marker via official filesystem MCP
- read_index_receipt: actual existing fixed public research index via WSL backend (not a new job)
- create_synthetic_receipt: 38-byte fixed synthetic output, exclusive creation, repeat does not overwrite

Actual catalog exactly these three. Actual read, known public index digest, first exclusive create and second no-write, and direct rejection of hidden filesystem read, job start, and browser navigation passed. Readback SHA-256: 32947bdb7c4f25ecdd3e535b9deb6c91369fd1d67ffba1c45e7860674965b697. Existing broad local candidate and original pilot left unchanged.

## Next
A fresh isolated remote trial, only after separate user authorization and review; no generic proxy callbacks, user-supplied shell/path, desktop/browser access, new fee or indefinite connection. Need fresh synthetic state, validate process cleanup including WSL guest and actual tunnel, explicit deadline/stop, sanitized launch environment and dummy callback rejection, user-performed credential input without storage, then actual native connect. Long-term service and encrypted real credential storage remain separate decisions. No independent reviewer or production security/remote PASS claimed.

References: https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects ; https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-assignprocesstojobobject ; https://gofastmcp.com/docs/servers/providers/proxy .
