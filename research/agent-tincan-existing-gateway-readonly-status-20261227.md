# Tincan existing gateway read-only status check — 2026-12-27

**PASS_SCOPED: management authorization and effective SDK status now agree.** This is not a successful Funnel listener or native Dot OAuth test. The earlier immediate failing branch remains proven; delayed control-plane/SDK convergence is plausible, not a demonstrated causal diagnosis.

Owner authorized exactly one existing-node read-only test. Original Windows/WSL machine reconnected after an observed offline interval. The existing ordinary WSL user, gateway state file presence (without reading its contents), and zero active pilot relay processes were verified. No new Tailscale device, auth key, credential transfer, enrollment, network-policy edit, certificate request, public listener or external agent task.

Official Go 1.27.5 Linux x86-64 toolchain downloaded into the isolated pilot directory and checked against [official SHA-256](https://go.dev/dl/) 174b28eaedab04ef98bf14ee72d24122d14f66fcde618c76028b61d9f88fff91; actual version matched. Used [Tailscale official tsnet.Server API](https://tailscale.com/docs/reference/tsnet-server-api), specifically LocalClient and Status against the existing embedded node, with bounded status observations, no Up (which resets serve state), no Listen/ListenFunnel, no certificate getter, no new login, no preference edits. The first build-only module tidy ran in too broad a module directory and failed; the corrected isolated source directory built successfully, before any node start. One live diagnostic run only, with SDK v1.104.4 and existing identity comparison. No service installed globally.

Raw sanitized status records from the one actual execution:

```jsonl
{"elapsed_seconds":0,"backend_state":"NoState","identity_matches":false,"self_online":false,"https_cap":false,"funnel_cap":false,"cert_domain_count":0,"expected_domain_present":false}
{"elapsed_seconds":3,"backend_state":"Running","identity_matches":true,"self_online":true,"https_cap":true,"funnel_cap":true,"cert_domain_count":1,"expected_domain_present":true}
```

Matching effective capability observed; exit 0. After closing the SDK node, probe process count 0 and Tincan pilot relay process count 0. Output is limited to matching boolean values and counts; no hostname, tailnet IP, stable node ID, key or auth material published.

Local original artifact SHA-256:
- source 75b4ac695f69b45da13636ed4176ebdee481dd631ea5355e5211d8c355237463
- go.mod 0904fe0651d9af0ca85ac7154102772cd3f53e2a32f46c294ad13b9775cdccf8
- go.sum ea488afe2695482d86e3bcaf23de68284d3c67ab79e25682f8460eac5af65fc0
- executable 2ff1bdabf6589db0af090c0e88d5770af9324aa16653d7018e5f53af64cb69c2
- original log 47e660f8e7610aa57003bf10f4cb951ae0a5405ee45288eb04ea9fdb1bd025c6 (765 bytes)

Binary build metadata: Go 1.27.5, tailscale.com v1.104.4 module checksum h1:3UXjZjDdD3o3FTYcdFARD1ZLyHOHdhQYqdYOjvbHSpk=. Same SDK release as Tincan. Prior fixed [root-cause audit](https://github.com/eleancorleone-png/DistillFlow-North-Star/blob/09c731fcdd86b8d69ced137782d41b6773bbf2c3/research/agent-tincan-funnel-root-cause-20261227.md) distinguishes exact error punctuation proving missing node HTTPS capability, not empty CertDomains. The new observation demonstrates that the prior administrative settings now appear on the actual existing gateway state. It does not show how or when convergence occurred, nor does it validate TLS issuance, a reachable public endpoint, or outer host OAuth. No new required engineering component: this is a status-only disposable diagnostic, not a replacement gateway.

Next: only if separately authorized, consider one bounded original Tincan v0.37.0 gateway end-to-end synthetic read-only connector test with unchanged scope and explicit teardown, using official integration. It may still fail; the prior approved diagnostic alone does not authorize re-opening the public listener. Preserve Hookdeck route and DF-FR.
