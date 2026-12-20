# CTF Forensics - Disk Recovery and Extraction Patterns - XFS Filesystem Reconstruction from Corrupted Metadata (BSidesSF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8F4FAAC037AEE760`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#xfs-filesystem-reconstruction-from-corrupted-metadata-bsidessf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When XFS superblock or allocation group metadata is corrupted but inodes are intact:

## Concept

Apply the documented XFS Filesystem Reconstruction from Corrupted Metadata (BSidesSF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented XFS Filesystem Reconstruction from Corrupted Metadata (BSidesSF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When XFS superblock or allocation group metadata is corrupted but inodes are intact:
- XFS Filesystem Reconstruction from Corrupted Metadata (BSidesSF 2025)

## Tools

python, file

## Phases

### analysis: Recognize XFS Filesystem Reconstruction from Corrupted Metadata (BSidesSF 2025)

When XFS superblock or allocation group metadata is corrupted but inodes are intact:

### exploitation: XFS Filesystem Reconstruction from Corrupted Metadata (BSidesSF 2025)

Apply the documented xfs filesystem reconstruction from corrupted metadata (bsidessf 2025) technique with challenge-specific parameters and inspect the result.

```bash
# Extract file from known inode extent
# startblock=104333, blockcount=256, block_size=4096
dd if=disk.img bs=4096 skip=104333 count=256 of=recovered.jpg

# Parse XFS inode structure (at known offset)
python3 -c "
import struct
with open('disk.img', 'rb') as f:
    f.seek(inode_offset)
    magic = f.read(2)  # 'IN' = 0x494e
    # Parse di_core (96 bytes): mode, uid, gid, nlink, size, etc.
    # Parse extent list: each extent = 16 bytes
    # startoff (54 bits) | startblock (52 bits) | blockcount (21 bits)
"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#xfs-filesystem-reconstruction-from-corrupted-metadata-bsidessf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
