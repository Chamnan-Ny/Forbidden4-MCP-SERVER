---
id: pwn-kernel-dirtypipe-dirtycred
name: DirtyPipe and DirtyCred kernel primitives
description: "Recognize and apply page-cache overwrite (DirtyPipe/CVE-2022-0847) and credential-object swapping (DirtyCred/CVE-2022-2588) kernel privilege escalation patterns in a local lab."
category: pwn
triggers: ["dirty pipe", "dirtypipe", "dirtycred", "cve-2022-0847", "cve-2022-2588", "pipe_buffer", "page cache overwrite", "credential swap", "cls_route"]
tools: ["python3"]
optional_tools: ["python3", "gcc", "unshare", "gdb", "pahole"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, windows-and-macos-kernel-exploitation]
references: [skill:pwn-category-overview, skill:windows-and-macos-kernel-exploitation]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.cve.org/CVERecord?id=CVE-2022-0847"
source_license: "Reference-documentation"
---
# DirtyPipe and DirtyCred kernel primitives

Use for local kernel exploitation challenges involving uninitialized pipe flags, page-cache writes, or credential swapping.

## Workflow

1. **Check target and kernel.** Determine kernel version, architecture, config, mitigations (`SMEP`/`SMAP`, KASLR, SELinux/AppArmor), and whether the vulnerable primitive exists. DirtyPipe affects Linux 5.8+ before 5.16.11/5.15.25/5.10.102.
2. **DirtyPipe primitive.** The bug leaves `PIPE_BUF_FLAG_CAN_MERGE` stale in `pipe_buffer.flags`. Fill and drain a pipe so every ring slot carries the stale flag, `splice()` one byte from the read-only target file just before the desired offset into the pipe, then `write()` payload bytes; they merge into the page cache backing the file. Respect constraints: cannot write across a page boundary, cannot start at page offset 0, and cannot extend the file. Typical targets are a SUID binary or `/etc/passwd`; restore or use a private lab image.
3. **DirtyCred primitive.** Use a kernel UAF/double-free (for example the cls_route filter bug with handle 0) to free a privileged credential/file object and reallocate it as an unprivileged one. Swap an unprivileged process's `cred` with root credentials, or swap a read-only privileged file's `struct file` with an attacker-controlled file to gain write/read. Handle cross-cache and slab hardening, and pause execution with userfaultfd/FUSE or file locks where available.
4. **Build and verify.** Compile a minimal local exploit against the provided kernel/harness, run it inside the lab, and verify with `id`, reading the protected marker, or opening the flag path. Record kernel version, struct offsets, and the exact trigger sequence.
5. **Stability and cleanup.** Re-run to confirm reliability, note race conditions and cache state, and do not leave modified system binaries in the lab image.

## Guardrails

Only run against provided local kernels/QEMU images in the authorized challenge environment.

## Research basis

- Primary reference: https://www.cve.org/CVERecord?id=CVE-2022-0847 and https://dirtypipe.cm4all.com/
- Secondary reference: https://www.cve.org/CVERecord?id=CVE-2022-2588 and https://i.blackhat.com/USA-22/Thursday/US-22-Lin-Cautious-A-New-Exploitation-Method.pdf
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
signals = [term for term in [b"dirtypipe", b"dirty pipe", b"dirtycred", b"pipe_buffer", b"cls_route", b"5.16", b"5.15", b"5.10", b"cve-2022-0847", b"cve-2022-2588"] if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "signals:", [s.decode(errors="replace") for s in signals])
for proc in ["/proc/version", "/proc/sys/kernel/unprivileged_bpf_disabled"]:
    try:
        print(proc, Path(proc).read_text(errors="replace").strip()[:160])
    except OSError:
        pass
```
