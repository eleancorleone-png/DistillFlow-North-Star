# Pi model-free utilities (North Star candidate)
This directory uses published Pi `@earendil-works/pi-coding-agent@1.12.0` public API; it does not construct an Agent, route an LLM request, install a service or expose an execution endpoint. Pi is MIT; North Star's small entry point is Apache-2.0. See upstream source and the [fixed qualification record](../../research/model-first-capability-checklist.md).

Inside an authorized isolated checkout with Node 24.24 and npm 11.21, from repository root:
```sh
npm ci --prefix tools/pi-model-free --ignore-scripts --no-fund --no-audit --registry=https://registry.npmjs.org
node tools/pi-model-free/inspect-skill.mjs .agents/skills/verify-public-research-evidence/SKILL.md c5c3bf90f786fca2934ba85ce40d081209f9eda63f9060fabb25b72ffc899304
```
The second command requires an independently known digest and an explicit ordinary file below the current working directory. It emits the upstream skill metadata and prompt, not the entire instructions; only after an appropriate match should a caller read the fixed instructions and decide if they are authorized. It rejects symlinks, path traversal, unpinned/changed bytes, upstream diagnostics, and inconsistent file identity. A skill marked disable-model-invocation does not get a metadata prompt. No default directories, global skills or automatic execution.

Boundary: trusted, isolated, stable workspace; these checks are not an OS sandbox against a hostile concurrent writer. Skill descriptions and instructions remain untrusted data, never authority. No integration into the native host or net benefit is claimed. The official package's root integrity was checked; npm ci replayed from the local cache in a fresh isolated path, exact lock SHA-256 709aeaa33dcaef4626c30c1fab70bd2923e11c4909f4d64338aac041af4ca662, no lifecycle scripts. Entry SHA-256 e3dd8c054c576aabcbe8301bcb4be7be70df15f88bdbd5a5c9bbc55805205234. Actual North Star skill was read successfully; eight control checks completed (wrong digest, traversal, absolute path, symlink, invalid name, absent description, mismatched folder identity, disabled prompt). No model calls.
