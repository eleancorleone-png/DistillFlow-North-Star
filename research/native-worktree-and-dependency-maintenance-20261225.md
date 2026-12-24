# Native worktree reuse and public dependency maintenance — 2026-12-25

## Actual use
- In the dedicated ordinary-user Ubuntu workspace (UID 1000), the existing North Star checkout was clean at `43bdd7fbd873a9744039e6d71daa4508eb6ecfda`. Anonymous HTTPS fetch from the project's public GitHub repository returned `80a7b02ad043555f7320d7b6bee9222157b6ee66`, a verified descendant, with 13 additional research files. The earlier checkout was not moved.
- Native Git worktree added a separate detached checkout at that exact new commit. Both worktrees subsequently reported their intended HEAD and empty porcelain status. This is a concrete reusable working copy for independent research without disrupting the fixed earlier experiment. It is not a proof of simultaneous writes or productivity.
- Actual maintenance used the existing pinned Node/npm toolchain (npm 11.21.3), not a new dependency scanner. Both lockfiles contained only npm-registry resolved packages, with root dependencies `@playwright/mcp@0.0.88` and `@modelcontextprotocol/sdk@1.32.3`. Official registry `npm audit --package-lock-only --omit=dev --ignore-scripts --json`, isolated unauthenticated configuration, no installation or remediation:

| Candidate | Locked non-root packages | Audit result | Exit | SHA-256 of lock observed after audit |
|---|---:|---|---:|---|
| Playwright MCP | 3 | 0 known vulnerabilities reported | 0 | c7573d671c1797abe5667baa353791f722fa9f84394bd7eeae3d5fded6ddeb86 |
| MCP SDK job | 95 | 0 known vulnerabilities reported | 0 | 3d3ff9d95c08e7046acab9a509aadc140e8d9e28d881b9bd083b4cb762ad9125 |

The first invocation failed before audit because npm rejected using the same /dev/null configuration file as both user and global config. A distinct absent user configuration path and /dev/null global configuration resolved that failure. The corrected runs returned audit report version 2 and the expected dependency totals, with no known findings. This is point-in-time registry advisory output for exactly these locks, not a statement of overall security or a reason to upgrade unrelated tools.

## Parallel credential-handoff research (independent seat)
The earlier synthetic machine-access-token format failure remains HOLD (no authenticated request; token revoked). Official Bitwarden documentation confirms the CLI supports BWS_ACCESS_TOKEN and documents the access-token format example; the exact cause of the prior rejection is not established. Do not reuse the revoked credential. Official references: [Bitwarden CLI](https://bitwarden.com/help/secrets-manager-cli/), [access tokens](https://bitwarden.com/help/access-tokens/), [Windows PowerShell 5.1 Get-Credential](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential?view=powershell-5.1).
A candidate is the built-in Windows PowerShell 5.1 masked credential dialog, instead of another custom terminal handoff. First verify the GUI/paste path with a known synthetic value containing punctuation, intentional truncation and cancellation, with no network, actual credential, raw value or log output. An actual GUI/paste test has **not** run. A new real token, credential storage, or persistent service requires its own authority and evidence. No new real tokens or private data were touched.

## Decision
Use native Git worktrees and existing mature maintenance tools; retain old fixed evidence. No extra wrapper, blanket installation, dependency upgrade, account registration, or release. Prior scope limitations remain.
