# CTF Forensics - Disk Recovery and Extraction Patterns - Ext2 Orphaned Inode Recovery via fsck (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5012E0BEE582835`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#ext2-orphaned-inode-recovery-via-fsck-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(orphan): A file has been deleted from an ext2 filesystem, leaving an orphaned inode. The file doesn't appear in any directory listing, but fsck detects the unattached inode and can reconnect it to /lost+found.

## Concept

Apply the documented Ext2 Orphaned Inode Recovery via fsck (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Ext2 Orphaned Inode Recovery via fsck (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (orphan): A file has been deleted from an ext2 filesystem, leaving an orphaned inode. The file doesn't appear in any directory listing, but fsck detects the unattached inode and ca
- Ext2 Orphaned Inode Recovery via fsck (BSidesSF 2026)

## Tools

file, sleuthkit

## Phases

### analysis: Recognize Ext2 Orphaned Inode Recovery via fsck (BSidesSF 2026)

(orphan): A file has been deleted from an ext2 filesystem, leaving an orphaned inode. The file doesn't appear in any directory listing, but fsck detects the unattached inode and can reconnect it to /lost+found.

### exploitation: Ext2 Orphaned Inode Recovery via fsck (BSidesSF 2026)

Apply the documented ext2 orphaned inode recovery via fsck (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Mount the image — no flag visible
sudo mount -o loop disk.img /mnt
ls /mnt  # Nothing useful

# Run fsck to detect orphaned inodes
sudo umount /mnt
e2fsck -y disk.img
# Output: "Unattached inode 13"
# Output: "Connect to /lost+found? yes"

# Re-mount and check lost+found
sudo mount -o loop disk.img /mnt
ls /mnt/lost+found/
# Found: #13
file /mnt/lost+found/\#13  # Identify file type (e.g., PNG)
cp /mnt/lost+found/\#13 recovered_flag.png
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#ext2-orphaned-inode-recovery-via-fsck-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
