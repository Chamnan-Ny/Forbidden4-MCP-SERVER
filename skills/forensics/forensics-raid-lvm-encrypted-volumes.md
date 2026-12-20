---
id: forensics-raid-lvm-encrypted-volumes
name: RAID, LVM, and encrypted volume reconstruction
description: "Reconstruct RAID/LVM/APFS/ZFS/Btrfs/VMDK/VHDX layers and unlock encrypted volumes using recovered keys, memory artifacts, or configuration."
category: forensics
triggers: ["raid", "lvm", "luks", "bitlocker", "filevault", "apfs", "zfs", "btrfs", "encrypted disk", "vmdk", "vhdx", "cryptsetup", "disk image"]
tools: ["python3"]
optional_tools: ["mmls", "fls", "icat", "cryptsetup", "dislocker", "libfvde", "zfs", "btrfs", "qemu-nbd", "kpartx", "losetup", "debugfs"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 91
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, gap-forensics-disk-encryption-vmdk]
references: [skill:forensics-category-overview, skill:gap-forensics-disk-encryption-vmdk]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# RAID, LVM, and encrypted volume reconstruction

Use for disk images or firmware dumps with partitions, RAID, volume managers,
or encrypted filesystems. Always work on copies and mount read-only.

## Workflow

1. **Identify layers** from magic/headers: MBR/GPT, LUKS header, BitLocker
   `-FVE-FS-`, APFS container, ZFS/Btrfs, LVM2 metadata, MD RAID superblocks,
   VMDK sparse/VHDX differencing, E01/dd. Parse metadata before mounting.
2. **Assemble the stack read-only**: virtual disk -> partition -> RAID/LVM ->
   filesystem. Preserve a manifest of offsets/sizes; note missing disks or
   sparse extents. For RAID-5 recover a missing member by XORing present disks.
3. **Recover keys**: search adjacent files for keyfiles, labels, recovery
   passwords; inspect memory/pagefile/hibernation for keys or passphrases;
   inspect TPM metadata/escrow; query available key slots. For LUKS test
   recovered passphrases on a loop copy; for BitLocker use recovery key or
   memory key extraction; for APFS/FileVault/TrueCrypt inspect key wrap metadata.
4. **Unlock and mount** a private copy (never the evidence image). If only
   deleted/snapshot data is needed, inspect metadata/snapshots before full
   mount (ZFS snapshots, APFS snapshots, VSS, LVM snapshots).
5. **Recover evidence**: filesystem timeline, deleted entries, hidden files
   in unallocated/slack space, xattrs/resource forks, and file contents. Record
   offsets/hashes for every recovered artifact.

## Failure branches

If a layer fails to parse, check endianness, sector size, offset alignment,
and whether the image is a split/sparse/differencing format. Do not guess a
passphrase by brute force unless the challenge clearly supports a bounded
wordlist and scope allows it.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["luks", "bitlocker", "-fve-", "apfs", "zfs", "btrfs", "lvm2", "raid", "vmdk", "vhdx", "veracrypt", "truecrypt", "ext4"]
optional = ["mmls", "fls", "icat", "cryptsetup", "dislocker", "libfvde", "zfs", "btrfs", "qemu-nbd", "kpartx", "losetup", "debugfs"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
