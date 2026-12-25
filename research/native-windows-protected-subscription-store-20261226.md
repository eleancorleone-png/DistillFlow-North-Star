# North Star · Native Windows protected subscription store qualification (2026-12-26)

Status: **GO_SCOPED_SYNTHETIC / live Events HOLD**.

## Actual execution
- Dedicated ordinary Windows account, medium-integrity token, no Administrators group. Isolated 23-byte non-overwriting write and readback passed. WSL2 distro discovered; no elevation.
- A1: Windows CurrentUser DPAPI with randomly generated synthetic 32-byte value; two fresh processes matched expected HMAC. Wrong reference, claimed identity, expiry, modified ciphertext and deletion denied. No known plaintext in candidate files. No cross-account test.
- Independent readback identified unprotected expiry metadata, check/use and revoke races, claim vs real OS identity, no SQLite integration. A1 remains primitive-only evidence.
- A2 on the same qualified ordinary account: existing pywin32 / Python 3.12.16 / SQLite 3.55.0, native CryptProtectData using CurrentUser and UI_FORBIDDEN, SQLite WAL and BEGIN IMMEDIATE; full record (secret, SID, fixed workspace/ref, generation, expiry, endpoint) protected; plaintext index reconciled against decrypted envelope. One new isolated test database, random synthetic values; no actual account secrets or network requests.
- Fifteen actual assertions passed: two fresh process signs, wrong reference/generation/endpoint, expiry index tamper, ciphertext tamper, stale provision/revoke, newer generation retained, actual expiry, concurrent same-generation revoke one winner, post-revoke denial, null ciphertext tombstone, no known plaintext (raw/hex/base64) in SQLite candidate database/WAL files. No real platform subscription, request or model inference.

## Independent review
A2 code and actual receipt separately read back, 15 results matched test paths. Qualified for bounded synthetic store use; not independent rerun. Acknowledged limitations: no different OS user or ACL attack experiment, no same-user adversary or backup/rollback/physical/volatile residue guarantee. A DB rollback may restore old generations; monotonic generation is DB-local. Encrypted historical bytes may remain decryptable under same account. Signing inside a serialized transaction is not atomic with external HTTPS dispatch. A previously signed event can outlive local revocation; platform cancellation/expiration and fresh pre-send state remain required. Clock rollback, concurrent sign/renew/delivery, verified official callback transport and native wake not demonstrated.

## Next
Before a separately authorized single finite native Dot pilot: actual official authenticated endpoint, callback verification, non-public-address rejection with TLS hostname preserved, exact event/fixture binding, bounded lease, cancellation and independent readback. Distinguish HTTP acceptance, identifiable new conversation turn, event-bound action and verified result. No secrets, callback URLs, account/device identifiers, or private runtime paths archived. No financial data or new fees.

Reference: [OpenAI MCP Events](https://developers.openai.com/plugins/build/mcp-events), [Windows DPAPI](https://learn.microsoft.com/windows/win32/api/dpapi/nf-dpapi-cryptprotectdata).