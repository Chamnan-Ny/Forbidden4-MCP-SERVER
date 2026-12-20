---
id: forensics-zfs-btrfs-xfs-f2fs-recovery
name: ZFS, Btrfs, XFS, and F2FS forensic recovery
description: "Parse modern copy-on-write and log-structured filesystems read-only to recover deleted files, snapshots, old TXG/subvolume roots, and metadata timelines."
category: forensics
triggers: ["zfs", "btrfs", "xfs", "f2fs", "uberblock", "dnode", "copy-on-write", "snapshot recovery", "filesystem forensics", "subvolume", "txg", "f2fs checkpoint"]
tools: ["python3"]
optional_tools: ["python3", "zdb", "zpool", "btrfs", "xfs_db", "xfs_repair", "dump.f2fs", "fls", "icat", "mmls"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, sqlite-wal-recovery-recover-erased-rows-from-uncheckpointed-frames]
references: [skill:forensics-category-overview, skill:sqlite-wal-recovery-recover-erased-rows-from-uncheckpointed-frames]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://openzfs.github.io/openzfs-docs/"
source_license: "Reference-documentation"
---
# ZFS, Btrfs, XFS, and F2FS forensic recovery

Use for disk images, VM disks, or filesystem snippets in CTF forensics. Work on copies and mount read-only.

## Workflow

1. **Identify the filesystem.** Check magic/offset: XFS `XFSB` at offset 0; Btrfs superblock at 0x10000 with magic `_BHRfS_M` (backup supers at 0x4000000 etc.); F2FS magic `0xF2F52010` at offset 1024; ZFS vdev labels at the start/end with uberblock magic `0x00bab10c` in the label ring. Confirm via `file`, `blkid`, or raw signature scan.
2. **Understand the metadata chain.** ZFS: vdev label/nvlist -> uberblock (highest valid TXG, older uberblocks are snapshots) -> MOS -> dnode/ZAP -> DSL dataset/snapshot -> ZPL -> block pointer -> checksum/decompress. Btrfs: superblock -> chunk tree -> root tree -> FS tree -> subvolume/snapshot roots. XFS: AG headers -> allocation group inode B+trees -> inode/data extents -> journal log. F2FS: checkpoint (CP) -> NAT/SIT/SSA -> node/data blocks.
3. **Recover deleted/old data.** For ZFS/Btrfs, do not rely on undelete: enumerate snapshots and older roots/TXGs and diff directory entries/content against the live tree; carve blocks pinned by old roots. For XFS, inspect inode extents, unallocated blocks, and the log (`norecovery` read-only mount). For F2FS, use checkpoint versions and node blocks.
4. **Use read-only tools.** Prefer `zdb` on a copy (never import a damaged pool read-write), `btrfs restore -o`, `xfs_db`/`xfs_repair -n`, `dump.f2fs`, and SleuthKit. Manually parse headers when tools reject a damaged image.
5. **Evidence.** Record image offset, fs block/transaction/TXG/root pointer, checksum verification, and SHA-256 of recovered files. Note whether recovery came from a snapshot, deleted inode, or unallocated space.

## Guardrails

Never mount untrusted/damaged images read-write; use loop offsets and read-only copies. Preserve original hashes.

## Research basis

- Primary reference: https://openzfs.github.io/openzfs-docs/ and https://openzfs.github.io/openzfs-docs/man/v0.8/8/zdb.8.html
- Secondary reference: https://btrfs.readthedocs.io/ and https://docs.kernel.org/filesystems/xfs.html and https://docs.kernel.org/filesystems/f2fs.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:4_000_000] if path.is_file() else b""
hits = []
if data[:4] == b"XFSB":
    hits.append("xfs")
if len(data) > 0x10040 and data[0x10040:0x10048] == b"_BHRfS_M":
    hits.append("btrfs")
if len(data) > 1028 and data[1024:1028] == bytes.fromhex("1020f5f2"):
    hits.append("f2fs")
if b"\x0c\xb1\xba\x00" in data or b"ZFS" in data[:4096]:
    hits.append("zfs_label_or_uberblock")
if b"_BHRfS_M" in data:
    hits.append("btrfs_backup_super")
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "fs_hits:", hits)
print("next: copy image, verify offsets, use read-only tools zdb/btrfs restore/xfs_db/dump.f2fs")
```
