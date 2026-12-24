# Mature credential management and login lifecycle — 2026-12-25

## Decision
For a single local Tunnel key, use OS-native Windows Credential Manager rather than building a vault. For the Owner's longer-term idea (manage development secrets from a browser, independently rotate and revoke access across machines), consider Bitwarden Secrets Manager Free, not a shared personal password vault. Its official Free plan currently documents unlimited secrets, up to 2 users, 3 projects and 3 machine accounts. No service account, subscription, direct cloud credential transfer or new fee authorized or created.

Use an isolated development project and scoped machine identity for a specific consumer, least access, separately authorized key enrollment and revocation. Cloud-vault bootstrap still needs one protected machine token. Do not give the model, generic MCP filesystem, browser or arbitrary shell a vault-read endpoint. Pin a trusted executable/consumer and inject only that consumer's authorized secret at runtime (not tool result, command-line literal, logs or repo). Even when secret material is not returned to the model, a same-user malicious process may access the local vault or runtime memory; this is not OS/process isolation. No full-vault access or arbitrary secret list.

## Actual dedicated ordinary Windows tests
Reused Windows built-in Credential Manager via previously installed pywin32. Only unique new synthetic target names, no enumeration/read of existing credentials.
- Initial local test stopped at pywin32 type conversion before writing (bytes not accepted for CredentialBlob).
- Corrected test wrote a fixed dummy string with computer-local persistence for the same user, then read it exactly in a separate process. Deleted only the synthetic item, confirmed absence.
- Separate end-to-end synthetic injection: one new dummy vault item read by exact name, fixed consumer received expected value via per-process environment, unrelated child received a cleared environment; deleted own dummy and verified absence. No real credentials involved.
- Native Windows Task Scheduler COM created a definition in memory only: InteractiveToken, LeastPrivilege, disabled, PT8H execution limit, IgnoreNew duplicate policy, logon trigger, fixed no-op action. No registration, no login/autostart change or service launch. This proves definition construction, not logon trigger or actual recovery. A logged-in dedicated account is required; a disconnected but still logged-in session was verified in the preceding Tunnel trial.

## Candidate next
If the Owner wants fastest local operation: separately authorize one restricted Tunnel credential via private local enrollment and a bounded ordinary-account trial; only after successful teardown consider longer service registration. If centralized web-managed credential access is preferred: enroll Bitwarden Free without paid trial, first test a synthetic secret under one read-only machine identity, then consider actual scoped access and local bootstrap protection. Use official CLI/SDK; no custom vault or raw generic read tool. Do not store Owner's unrelated passwords, trading accounts or personal credentials. No assertion of real credential access, remote Bitwarden use, restart/health recovery, or a persistent service.

Sources:
- https://learn.microsoft.com/en-us/windows/win32/api/wincred/ns-wincred-credentialw
- https://learn.microsoft.com/en-us/windows/win32/api/wincred/nf-wincred-credwritew
- https://learn.microsoft.com/en-us/windows/win32/taskschd/principal-logontype
- https://bitwarden.com/help/secrets-manager-plans/
- https://bitwarden.com/help/secrets-manager-cli/
- https://bitwarden.com/help/access-tokens/
- https://bitwarden.com/help/machine-accounts/
