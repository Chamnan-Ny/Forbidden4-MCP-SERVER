---
id: pwn-userland-kernel-race-toctou
name: TOCTOU and race-condition exploitation in userland/kernel
description: "Find and amplify race windows in file operations, kernel objects, and multi-threaded parsers using synchronization, heap sprays, and window extension."
category: pwn
triggers: ["race condition", "toctou", "use after free", "double fetch", "userfaultfd", "fuse", "thread race", "kernel race", "madvise"]
tools: ["python3"]
optional_tools: ["pwntools", "gdb", "strace", "qemu-system-x86_64", "python3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 85
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, gap-pwn-uaf-overlap]
references: [skill:pwn-category-overview, skill:gap-pwn-uaf-overlap]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# TOCTOU and race-condition exploitation in userland/kernel

Use when the vulnerability requires winning a timing window (check-then-use,
double fetch, UAF, file swap) rather than a single deterministic payload.

## Workflow

1. **Model the race window**: identify the shared object/state, two concurrent
   operations, exact check vs use order, synchronization primitives, CPU/core
   constraints, and whether failure is recoverable/safe.
2. **Classify primitive**: double-fetch/TOCTOU in kernel copy_from_user, file
   path/stat→open swap, UAF between free and reuse, refcount bug, or parser
   concurrency; determine whether you need repeated attempts or a single
   amplified hit.
3. **Widen the window**: block the second operation using `userfaultfd`, FUSE,
   `madvise(MADV_DONTNEED)`, slow filesystem/IO, CPU affinity pinning, priority
   inversion, or heap spraying; respect kernel version/config restrictions and
   check if unprivileged userfaultfd is allowed.
4. **Stabilize with threads/processes**: synchronize start with barriers/futex/
   eventfd, retry loops in forked children, pin cores, monitor successful state
   transition rather than fixed sleeps. For exploit targets, detect win by
   controlled file/credential change.
5. **Validate** under local QEMU/container and record exact timing/lock state;
   combine with heap/FSOP/ROP primitive once race succeeds.

## Guardrails

Keep race attempts bounded to avoid host starvation/DoS; test kernel races
only in isolated VMs with snapshots and authorized scope.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["pthread", "thread", "mutex", "atomic", "fork", "copy_from_user", "fuse", "userfaultfd", "madvise", "toctou", "double fetch"]
optional = ["pwntools", "gdb", "strace", "qemu-system-x86_64", "python3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
