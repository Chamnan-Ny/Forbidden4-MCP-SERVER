# CTF Forensics - Advanced Disk and Memory Techniques - Deleted Partition Recovery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAC8BA54AD698293`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#deleted-partition-recovery
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Till Delete Do Us Part): USB image with deleted partition table.

## Concept

Apply the documented Deleted Partition Recovery technique when a challenge shows the same pattern.

## Objective

Apply the documented Deleted Partition Recovery technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Till Delete Do Us Part): USB image with deleted partition table.
- Deleted Partition Recovery

## Phases

### analysis: Recognize Deleted Partition Recovery

(Till Delete Do Us Part): USB image with deleted partition table.

### exploitation: Deleted Partition Recovery

Apply the documented deleted partition recovery technique with challenge-specific parameters and inspect the result.

```bash
# Check for partitions
fdisk -l image.img              # Shows no partitions

# Recover partition table
testdisk image.img              # Interactive recovery

# Or use kpartx to map partitions
kpartx -av image.img            # Maps as /dev/mapper/loop0p1

# Mount recovered partition
mount /dev/mapper/loop0p1 /mnt/evidence

# Check for hidden directories
ls -la /mnt/evidence            # Look for .dotfolders
find /mnt/evidence -name ".*"   # Find hidden files
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-advanced.md#deleted-partition-recovery

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
