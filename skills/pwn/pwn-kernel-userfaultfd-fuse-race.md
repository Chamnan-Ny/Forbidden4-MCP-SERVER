---
id: pwn-kernel-userfaultfd-fuse-race
name: Kernel race widening with userfaultfd and FUSE
description: "Use userfaultfd/FUSE to pause kernel execution during copy-from-user and widen TOCTOU or double-fetch race windows in local kernel exploitation."
category: pwn
triggers: ["userfaultfd", "uffd", "fuse race", "kernel race", "toctou", "double fetch", "setxattr race", "dirty pagetable", "page fault race", "copy_from_user"]
tools: ["python3"]
optional_tools: ["python3", "gcc", "gdb", "qemu-system-x86_64"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, gap-pwn-race-window]
references: [skill:pwn-category-overview, skill:gap-pwn-race-window]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.kernel.org/admin-guide/mm/userfaultfd.html"
source_license: "Reference-documentation"
---
# Kernel race widening with userfaultfd and FUSE

Use for local kernel challenges where a race window exists between validation and use of userspace memory.

## Workflow

1. **Locate the race.** Identify a syscall path that reads userspace memory twice or copies an object then later dereferences it (`copy_from_user`, `setxattr`, `msg_msg`, `io_uring`, `keyctl`, `pipe`, `userfaultfd`-related bugs). Determine whether a single thread can block the faulting copy while another thread mutates the same page.
2. **Check availability.** Test whether `vm.unprivileged_userfaultfd` allows kernel faults; otherwise check for `UFFD_USER_MODE_ONLY` limitations, CAP_SYS_PTRACE, or use a FUSE-backed mmap/read to slow down a filesystem-backed copy instead. If the challenge kernel has `userfaultfd` disabled, use `FUSE` (`/dev/fuse`), `io_uring` delays, or user namespace tricks where allowed.
3. **Build the pause harness.** Register a missing page with userfaultfd (`UFFDIO_REGISTER` + `UFFDIO_API`), start the victim syscall on a buffer crossing that page, and in the handler thread wait for the fault event. While the kernel thread is paused at the fault, mutate shared state or reallocate the target object; then resolve the page with `UFFDIO_COPY`, `UFFDIO_ZEROPAGE`, or `UFFDIO_CONTINUE`.
4. **Convert to primitive.** Use the widened window to achieve UAF/double-free, arbitrary free, out-of-bounds write, or page-table UAF depending on the bug. Stabilize the allocator (heap grooming/cross-cache) and leak KASLR if needed.
5. **Verify and record.** Prove the primitive with a controlled local target (root shell or protected marker read), and record the syscall sequence, fault page, timing, and kernel configuration. Test in QEMU snapshots so crashes are repeatable.

## Guardrails

Only test authorized QEMU/local kernels or challenge instances. Avoid destabilizing shared hosts.

## Research basis

- Primary reference: https://docs.kernel.org/admin-guide/mm/userfaultfd.html
- Secondary reference: https://man7.org/linux/man-pages/man2/userfaultfd.2.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
signals = [term for term in [b"userfaultfd", b"uffd", b"fuse", b"setxattr", b"msg_msg", b"io_uring", b"keyctl", b"copy_from_user", b"race"] if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "signals:", [s.decode(errors="replace") for s in signals])
for proc in ["/proc/sys/vm/unprivileged_userfaultfd", "/dev/fuse"]:
    p = Path(proc)
    print(proc, "exists=", p.exists(), "value=", (p.read_text(errors="replace").strip() if p.is_file() else ""))
```
