# North Star WSL2 workspace qualification — 2026-12-25 (UTC+08)

Status: GO_SCOPED native ordinary-user development workspace; not remote Linux MCP, general shell, or strengthened host isolation.

1. Initial ordinary Windows user query found WSL default version 2 and no distribution. First official Ubuntu 24.04 download/install failed on registration with HCS_E_HYPERV_NOT_INSTALLED. Firmware virtualization reported true; Windows HypervisorPresent false; no distro registered and no target install directory. No automated Windows administrator actions were taken.
2. Owner enabled the required Windows feature and restarted manually. HypervisorPresent subsequently true. One same-scope retry of official WSL install with web-download and no-launch succeeded, registered NorthStarUbuntu in WSL version 2; initial ext4.vhdx size 1,421,869,056 bytes. No other distro or account modified.
3. Owner launched and initialized the distribution. Actual guest UID 1000, Ubuntu 24.04.5 LTS, WSL2 kernel 6.18.58.1; Python, Git and curl present, Node not on guest PATH. No sudo or root operations.
4. Created native Linux home workspace with mode 0700 and synthetic marker (SHA-256 654953f23b53b3ab76bc3743ddc146e62cac6663a2711b838d9e795edce84201). Independent new ordinary-user WSL process read same hash and verified actual Linux filesystem rather than Windows-mounted directory. NVIDIA GPU interface present; vendor status query succeeded (no inference or benchmark).
5. Windows MCP 15-minute synthetic trial was no longer running after restart.

Boundary: WSL default mounts Windows drives; the guest is a developer environment, not a security sandbox. Only the dedicated Linux native home workspace has been used. Future remote Linux MCP, persistent jobs, host mount/interop controls, tool provisioning, and CUDA workload validation require separate evidence and appropriate permission. See [Microsoft WSL documentation](https://learn.microsoft.com/en-us/windows/wsl/install).
