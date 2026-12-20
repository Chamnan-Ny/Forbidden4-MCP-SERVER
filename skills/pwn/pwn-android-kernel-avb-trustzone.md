---
id: pwn-android-kernel-avb-trustzone
name: Android kernel, AVB, and TrustZone exploitation
description: "Triage Android GKI/vendor kernel modules, boot images, AVB/dm-verity, SELinux policy, binder, and TrustZone/TEE interfaces; build local kernel privilege-escalation primitives and verify in an authorized emulator/device."
category: pwn
triggers: ["android kernel", "gki", "binder", "selinux bypass", "dm-verity", "avb", "boot.img", "vendor_boot", "trustzone", "qualcomm", "android exploit"]
tools: ["python3"]
optional_tools: ["python3", "adb", "rizin", "objdump", "unpack_bootimg", "avbtool", "magiskboot", "gdb", "qemu-system-aarch64"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview, pwn-kernel-qemu-escape-chain]
references: [skill:pwn-category-overview, skill:pwn-kernel-qemu-escape-chain]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://source.android.com/docs/core/architecture/kernel"
source_license: "Reference-documentation"
---
# Android kernel, AVB, and TrustZone exploitation

Use for authorized Android emulator/device CTF challenges.

## Workflow

1. **Unpack boot artifacts.** Identify `boot.img`/`vendor_boot`/`init_boot`, kernel version and GKI/vendor modules, `vendor_bootconfig`, DTB, ramdisk, AVB/vbmeta flags, dm-verity, SELinux policy, and Android version/security patch. Inspect kernel modules and `/proc/config.gz`/config for mitigations and enabled drivers.
2. **Map attack surface.** Enumerate device drivers, binder, ashmem, ion/dma-buf, io_uring, netfilter/nftables, filesystems, and vendor ioctls exposed to apps/shell. Use `pahole`/BTF or symbols for struct offsets; look for UAF/OOB/race/type confusion reachable within SELinux domain.
3. **Build kernel primitive.** Achieve read/write or task credential overwrite; handle KASLR, PAN/UAO, CFI, SELinux enforcement, and namespace/init checks. If SELinux blocks execution, combine with policy/domain abuse or a kernel credential/security blob overwrite.
4. **Handle AVB/TrustZone boundaries.** For AVB/dm-verity challenges, verify whether verified boot is disabled/unlocked, exploit a logic flaw in vbmeta/rollback, or only patch copies in the lab. For TrustZone/TEE, inspect QSEE/Trusty TA loading, SMC calls, and shared buffers; do not assume kernel compromise grants TEE access.
5. **Verify.** Run in the provided emulator/device, confirm uid 0/kernel read or protected marker, and record build fingerprint, kernel/module offsets, primitive, SELinux context, and trigger sequence.

## Research basis

- Primary reference: https://source.android.com/docs/core/architecture/kernel and https://source.android.com/docs/security/features/verifiedboot
- Secondary reference: https://source.android.com/docs/security/features/selinux and https://source.android.com/docs/core/architecture/kernel/generic-kernel-image
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"android", b"gki", b"binder", b"avb", b"vbmeta", b"selinux", b"vendor_boot", b"verity", b"trustzone"]
hits = [term.decode() for term in terms if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "android_kernel_signals:", hits)
print("next: unpack boot/vendor_boot, inspect modules/config/SELinux/AVB and driver ioctl surfaces")
```
