# Agent Tincan gateway: bounded read-only root-cause audit (2026-12-27)

Disposition: **HOLD — immediate failing condition proven; underlying control-plane/SDK cause unverified.** No third deployment, no new agent identity, no OAuth login, no live credentials, no alternate gateway, no change to the approved network during this audit.

## Actual evidence

Official stable Tincan v0.37.0 commit 1864819c398d8bea801268bb11cddeb4fa9ae960; its go.mod pins tailscale.com v1.104.4. The original isolated WSL binary had previously been verified by SHA-256.

Two existing log files were independently read on the original host. Their SHA-256 digests respectively were 8b6e7604e1461626c80a8e78605c59db087eec2c1d1f98e69948ee054673d0a1 and 910de21e057074d7ca5ab7cf5908dea2d8412dd37f02dd20fb522c715a1d571f. Both record the identical full error:

```
tincan: chatgpt gateway: Funnel not available; HTTPS must be enabled. See https://tailscale.com/s/https. (Funnel needs HTTPS certificates and the funnel node attribute in your tailnet policy)
```

The first gateway auth loop reports Starting at 17:48:29 local; the second reports Running at 17:57:36. Both exit 1. The original-host process check found zero pilot relay processes; an old socket pathname exists, not evidence of a functioning process. It was not accessed. No state file or secrets were read.

The administrative DNS page shows MagicDNS active, HTTPS active, and a valid tailnet suffix. The gateway machine detail lists a specific full DNS name and matching TLS certificate domain, and status **Machine not connected**; gateway last seen 17:48, relay last seen 17:57. The exact scoped gateway tag and funnel node attribute are present in saved policy, with only the gateway tagged. Neither a configured domain nor administrative policy proves client-side capabilities or certificate issuance. Raw account, endpoints, IDs and login material are deliberately omitted.

## Fixed source attribution

- [Tincan relay.go 1025–1048](https://github.com/mvanhorn/agent-tincan/blob/1864819c398d8bea801268bb11cddeb4fa9ae960/internal/cli/relay.go#L1025-L1048): separate gateway tsnet server, Up, ListenFunnel, close on error and annotate error. No evidence of completed OAuth gateway.
- [Tailscale v1.104.4 ipn/serve.go 647–665](https://github.com/tailscale/tailscale/blob/v1.104.4/ipn/serve.go#L647-L665): NodeCanFunnel returns the exact HTTPS error **with a terminal period after /https** when nodecap.HTTPS is absent. The separate Funnel attribute and port checks follow it.
- [Tailscale v1.104.4 tsnet.go 1600–1624](https://github.com/tailscale/tailscale/blob/v1.104.4/tsnet/tsnet.go#L1600-L1624): ListenFunnel invokes CheckFunnelAccess before checking CertDomains. That later branch's error string does **not** contain the terminal period. The original log has the period. Thus failure occurred at node HTTPS capability check, not at empty CertDomains; gateway's effective Funnel capability and CertDomains remain UNKNOWN because checks were not reached. A missing HTTPS cap contrasts with the management UI's active setting. The later public DNS and ACME certificate path was not reached.
- [Tailscale v1.104.4 tsnet.go 573 onwards](https://github.com/tailscale/tailscale/blob/v1.104.4/tsnet/tsnet.go#L573-L630): Up uses backend Running status and status snapshot; it does not establish receipt of a fresh capability update after an admin change. The second gateway's stale last-seen field is suggestive only, not proof of sync delay.
- [Tailscale issue #9566](https://github.com/tailscale/tailscale/issues/9566) documents this identical failure signature caused by a NodeCapMap regression in 1.50.0; [merged fix #9567](https://github.com/tailscale/tailscale/pull/9567). Fixed 1.104.4 source uses CapMap through PeerStatus.HasCap; the old bug is not established to have recurred in 1.104.4. Public issue searches found no exact matching Tincan v0.37.0 report. Public DNS publication failures (#21698/#21829) are later-path failure classes and should not be conflated with the present missing-capability check.
- [Official Funnel docs](https://tailscale.com/docs/features/tailscale-funnel) confirm prerequisites; [Tincan adapter docs](https://github.com/mvanhorn/agent-tincan/blob/1864819c398d8bea801268bb11cddeb4fa9ae960/docs/adapters/chatgpt.md) describe the official gateway.

## Minimal next step (approval required before live node or network changes)

Keep existing relay stopped. The current evidence does not warrant changing ACLs, enabling broad Funnel, replacing Tailscale, renewing certificates, repeated deploys, or writing an alternative gateway. If the owner wants another bounded test, first qualify a supported read-only current-node status diagnostic with the exact existing isolated gateway, with no public listener, no new identity, no re-enrollment, no real data. Observe fresh control-plane status and HTTPS/Funnel caps and CertDomains. If fresh status still disagrees with admin settings, keep HOLD and use official maintainer/support issue path with separately authorized redacted evidence; only consider an official fixed release with relevant evidence. If status converges, a separately approved one-time end-to-end test can be considered. No capability bypass. Previously tested Hookdeck route remains independent and unchanged.

Cleanup: an earlier permanent test-node removal was rejected; no node was removed. A proposed unsaved permission-reduction edit was discarded on Owner's subsequent explicit read-only diagnosis request. Current test nodes are offline, not deleted; explicit Owner decision is needed for any further enrollment/public settings change. No OAuth token was created in this trial, no fee, no DF-FR data or process affected.
