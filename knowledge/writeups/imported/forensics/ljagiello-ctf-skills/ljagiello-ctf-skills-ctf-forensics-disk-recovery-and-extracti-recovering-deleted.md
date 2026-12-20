# CTF Forensics - Disk Recovery and Extraction Patterns - Recovering Deleted .git Repository from FAT Image (Square CTF 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3792B6070B307893`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-recovery.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#recovering-deleted-git-repository-from-fat-image-square-ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A FAT filesystem image with a deleted .git directory. Use TSK fls -r to list all files including deleted ones (marked with *). Extract deleted inodes with icat. Reconstruct the git object directory structure from the extracted files, then use git fsck and git log to recover commit history and flag.

## Concept

Apply the documented Recovering Deleted .git Repository from FAT Image (Square CTF 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Recovering Deleted .git Repository from FAT Image (Square CTF 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A FAT filesystem image with a deleted .git directory. Use TSK fls -r to list all files including deleted ones (marked with *). Extract deleted inodes with icat. Reconstruct the git
- Recovering Deleted .git Repository from FAT Image (Square CTF 2017)

## Tools

git

## Phases

### analysis: Recognize Recovering Deleted .git Repository from FAT Image (Square CTF 2017)

A FAT filesystem image with a deleted .git directory. Use TSK fls -r to list all files including deleted ones (marked with *). Extract deleted inodes with icat. Reconstruct the git object directory structure from the extracted files, then use git fsck and git log to recover commit history and flag.

### exploitation: Recovering Deleted .git Repository from FAT Image (Square CTF 2017)

Apply the documented recovering deleted .git repository from fat image (square ctf 2017) technique with challenge-specific parameters and inspect the result.

```bash
# Step 1: List all files including deleted ones (* prefix = deleted)
fls -r disk.img | grep '\*'
# Example output:
# r/r * 5:   .git/HEAD
# r/r * 6:   .git/config
# r/r * 7:   .git/objects/ab/cdef1234...

# Step 2: Extract deleted files by inode number
icat disk.img 5 > HEAD
icat disk.img 6 > config
# Repeat for all git object inodes

# Step 3: Rebuild .git directory structure
mkdir -p recovered/.git/objects/ab/
# Place each extracted object at its correct path

# Step 4: Recover commit history
cd recovered
git fsck --full        # Check object integrity, find dangling commits
git log --all          # Show all commits including unreferenced ones
git show  # Inspect specific commit for flag
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-recovery.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-recovery.md#recovering-deleted-git-repository-from-fat-image-square-ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
