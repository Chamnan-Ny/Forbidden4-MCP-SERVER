---
id: misc-hardened-container-escape-deep
name: Hardened container escape and capability abuse
description: "Assess containers with dropped capabilities/seccomp/no privileged flag for capability abuse, namespace/kernel escapes, and restricted runtime attack paths."
category: misc
triggers: ["container escape", "hardened container", "seccomp", "capabilities", "cap_sys_admin", "runc", "namespace", "cgroup", "docker escape"]
tools: ["python3"]
optional_tools: ["capsh", "unshare", "nsenter", "docker", "gdb", "python3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 85
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-docker-k8s]
references: [skill:misc-category-overview, skill:gap-misc-docker-k8s]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/trilwu/secskills"
source_license: "MIT"
---
# Hardened container escape and capability abuse

Use when a challenge gives a shell inside a container with restricted
capabilities/seccomp and asks to reach the host or a protected flag.

## Workflow

1. **Enumerate isolation**: uid/gid, capabilities/bounding set, seccomp profile,
   AppArmor/SELinux, namespaces/cgroup v1/v2, mounts and propagation, writable
   host bind mounts, devices, sockets, kernel version/modules, and exposed
   service accounts/tokens.
2. **Capability abusability**: `CAP_SYS_ADMIN` (mount/cgroup/bpf/namespace),
   `CAP_SYS_PTRACE` (host PID), `CAP_DAC_READ_SEARCH`, `CAP_NET_RAW`,
   `CAP_SYS_MODULE`, `CAP_SYS_RAWIO`; test with helper commands only at
   minimal proof level.
3. **Runtime/kernel paths**: accessible `docker.sock`/containerd socket,
   privileged helper/daemon, runc/container runtime CVE applicable to exact
   version, `/proc/sys/kernel/core_pattern`, cgroup release_agent, user
   namespace overlap, eBPF/kprobes if permitted, host path via `/proc/1/root`.
4. **Data/config paths**: mounted service-account tokens, cloud metadata from
   pod, host log/config files, leaked Docker/Kubernetes secrets, image layers.
5. **Verify** host access with a read-only command/flag capture; document exact
   primitive, kernel/runtime version, and prerequisites. Clean up reversible
   changes.

## Guardrails

Only escape the authorized challenge container/lab; never target shared or
production hosts. If escape requires a kernel exploit, test with snapshots.

## Research basis

- Source lead: https://github.com/trilwu/secskills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["docker", "container", "seccomp", "cap_", "namespace", "overlay", "proc", "cgroup", "runc", "host", "mount"]
optional = ["capsh", "unshare", "nsenter", "docker", "gdb", "python3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
