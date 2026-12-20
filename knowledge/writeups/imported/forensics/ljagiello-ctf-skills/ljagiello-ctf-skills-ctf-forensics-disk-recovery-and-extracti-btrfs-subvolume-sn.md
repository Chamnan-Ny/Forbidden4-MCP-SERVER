# CTF Forensics - Disk Recovery and Extraction Patterns - BTRFS Subvolume/Snapshot Recovery (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A9EF91B80F4A16D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#btrfs-subvolumesnapshot-recovery-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(turn-back-the-clock): Deleted files on a BTRFS filesystem may persist in snapshots or alternate subvolumes. The default mount shows only the active subvolume, but backup snapshots contain historical file states.

## Concept

Apply the documented BTRFS Subvolume/Snapshot Recovery (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented BTRFS Subvolume/Snapshot Recovery (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (turn-back-the-clock): Deleted files on a BTRFS filesystem may persist in snapshots or alternate subvolumes. The default mount shows only the active subvolume, but backup snapshots
- BTRFS Subvolume/Snapshot Recovery (BSidesSF 2026)

## Tools

file

## Phases

### analysis: Recognize BTRFS Subvolume/Snapshot Recovery (BSidesSF 2026)

(turn-back-the-clock): Deleted files on a BTRFS filesystem may persist in snapshots or alternate subvolumes. The default mount shows only the active subvolume, but backup snapshots contain historical file states.

### exploitation: BTRFS Subvolume/Snapshot Recovery (BSidesSF 2026)

Apply the documented btrfs subvolume/snapshot recovery (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```bash
# 1. Set up loop device
sudo losetup /dev/loop0 challenge.img

# 2. List available subvolumes
sudo btrfs subvolume list /dev/loop0
# Output: ID 256 gen 7 top level 5 path @
#         ID 257 gen 5 top level 5 path @backup

# 3. Mount the default subvolume (may show deleted files as missing)
sudo mount /dev/loop0 /mnt/default
ls /mnt/default/  # Flag file missing

# 4. Mount the backup subvolume
sudo mount -o subvol=@backup /dev/loop0 /mnt/backup
ls /mnt/backup/   # Flag file present!
cat /mnt/backup/flag.txt

# 5. Alternative: mount by subvolume ID
sudo mount -o subvolid=257 /dev/loop0 /mnt/backup
```

### analysis: BTRFS Subvolume/Snapshot Recovery (BSidesSF 2026) (implementation 2)

Apply the documented btrfs subvolume/snapshot recovery (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Show filesystem info
btrfs filesystem show /dev/loop0

# List all subvolumes (including snapshots)
btrfs subvolume list -a /mnt

# Show snapshot details
btrfs subvolume show /mnt/@backup

# Find deleted subvolumes (orphaned)
btrfs-find-root /dev/loop0
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#btrfs-subvolumesnapshot-recovery-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
