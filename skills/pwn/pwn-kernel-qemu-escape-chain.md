---
id: pwn-kernel-qemu-escape-chain
name: Kernel pwn and QEMU escape chain
description: "Workflow for kernel-driver and QEMU escape challenges: environment, mitigations, kernel objects, leaks, arbitrary write, and privilege/escape target selection."
category: pwn
triggers: ["kernel pwn", "bzImage", "initramfs", "vmlinux", "modprobe_path", "userfaultfd", "qemu escape", "io_uring", "nftables", "kernel module", "krop"]
tools: ["python3"]
optional_tools: ["qemu-system-x86_64", "gdb", "cpio", "binwalk", "vmlinux-to-elf", "rizin", "ROPgadget"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 92
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, gap-pwn-kernel-pwn]
references: [skill:pwn-category-overview, skill:gap-pwn-kernel-pwn]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Kernel pwn and QEMU escape chain

Use for Linux kernel modules, vulnerable ioctl handlers, kernel heap bugs, and
QEMU/hypervisor escape challenges. Keep kernel and userland artifacts separate.

## Workflow

1. **Unpack and inventory**: kernel version, `vmlinux`/symbol map, initramfs or
   rootfs, `run.sh` QEMU flags, vulnerable `.ko`, device permissions, init
   scripts, and available host tools. Check KASLR/KPTI/SMEP/SMAP and module
   hardening (freelist random/hardening, `CONFIG_SLAB_FREELIST_HARDENED`).
2. **Reproduce and instrument**: boot locally under QEMU; attach GDB with a
   stable breakpoint script; record oops/panic output and registers. Use the
   same kernel config as the challenge.
3. **Find the kernel primitive**: user->kernel copy size/overflow, UAF/double
   free, OOB index, module ioctl register/function pointer overwrite, or race.
   Identify suitable kernel objects: `msg_msg`/`msg_msgseg`, `pipe_buffer`,
   `seq_operations`, `tty_struct`, `sk_buff`, `nftables`, `io_uring`, or a
   custom driver struct; map cache/size classes.
4. **Build leak -> write -> escalation**: recover kernel base/physmap/text
   pointer through a demonstrated leak; obtain arbitrary read/write or a
   function-pointer/vtable overwrite; target `modprobe_path`/`core_pattern`,
   `commit_creds(prepare_kernel_cred(NULL))`, kernel ROP (KPTI trampoline if
   needed), or namespace/credential escape. For race primitives, consider
   userfaultfd/FUSE, `madvise(MADV_DONTNEED)`, cross-cache, or PTE overlap.
5. **Verify**: run the exploit repeatedly in fresh QEMU boots, then against the
   remote instance with pacing; capture root proof and the flag.

Keep an external environment lead (`Hyunsoo-ds/kpwn-kit`) in mind if you need a
non-interactive QEMU/GDB loop, but do not execute downloaded code without
review. Record exact offsets for each boot configuration.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["bzimage", "vmlinux", "initramfs", "ko", "ioctl", "modprobe", "commit_creds", "prepare_kernel_cred", "run.sh", "qemu"]
optional = ["qemu-system-x86_64", "gdb", "cpio", "binwalk", "vmlinux-to-elf", "rizin", "ROPgadget"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
