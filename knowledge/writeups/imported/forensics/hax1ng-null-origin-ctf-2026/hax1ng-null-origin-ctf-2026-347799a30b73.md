# Carrier

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-151C439B140EC5F5`
> Repository: hax1ng/null-origin-ctf-2026
> Original path: forensics/18-carrier/README.md
> Source: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/forensics/18-carrier/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Null Origin CTF 2026
**Difficulty:** 

## Description

A carrier is not the message. It is what the message rode in on. It is the part everyone throws away. We get four files: Note: part of the internal forensics chain — chain-internal flag format is Null0rigin{...} (with a zero). The 96 MiB carrier.img is omitted from this public repo (large binary artifact); the solve below reproduces against it. The short version: the flag was split one character per file, then every file was deleted. The *names* vanished, but ext4 still knew where each one-byte payload lived.

## Concept

Reproduce the documented solution for Carrier and recover the flag.

## Objective

Reproduce the documented solution for Carrier and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/5 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- The Vulnerability / Core Concept
- Exploitation

## Tools

file, sleuthkit

## Phases

### analysis: Initial Analysis

So it's a real ext4 filesystem — investigate it directly, no need to mount and risk changing it. The incident notes are load-bearing: Note the word created — not deleted, not modified. That distinction is the whole challenge. lsdel reports 77 deleted inodes (2263–2339), every one exactly one byte.

```bash
file carrier.img carrier.sealed verify
# carrier.img: Linux rev 1.0 ext4 filesystem data
```

**Expected:** Confirmed incident window (UTC):
2026-09-15T13:34:02+00:00 to 2026-09-15T13:34:03+00:00
Everything created outside that window is unrelated background activity.

### analysis: Initial Analysis (command 2)

So it's a real ext4 filesystem — investigate it directly, no need to mount and risk changing it. The incident notes are load-bearing: Note the word created — not deleted, not modified. That distinction is the whole challenge. lsdel reports 77 deleted inodes (2263–2339), every one exactly one byte.

```bash
dumpe2fs -h carrier.img 2>/dev/null          # 4096-byte blocks
debugfs -R 'ls -l -p /' carrier.img          # 2000+ random *.dat decoys
debugfs -R lsdel carrier.img                 # 77 deleted inodes, 2263..2339
```

**Expected:** Confirmed incident window (UTC):
2026-09-15T13:34:02+00:00 to 2026-09-15T13:34:03+00:00
Everything created outside that window is unrelated background activity.

### analysis: The Vulnerability / Core Concept

An inode stores a file's size, timestamps, and where its data blocks live; the filename lives separately in a directory entry. Deleting a file removes the directory entry and marks the inode/blocks reusable — but it does not immediately wipe the bytes. Until something overwrites those blocks, the data is recoverable. There are *two* groups of deleted one-byte files, and deletion time can't separate them — both were deleted during the incident. Creation time can. Using Sleuth Kit's istat to read

```bash
for inode in $(seq 2263 2339); do
    echo "== inode $inode =="
    istat carrier.img "$inode" | sed -n '/Inode Times:/,/Direct Blocks:/p'
done
```

**Expected:** show local EDT (UTC-4 on that date), so 09:34:02 EDT = 13:34:02 UTC — exactly the incident window.

### exploitation: Exploitation

icat extracts a file by inode. Read the in-window inodes in ascending order and concatenate their single bytes (solve_carrier.sh): The recovered bytes start 4e 75 6c 6c = Null and continue one character at a time to the closing brace. Verify:

```bash
for inode in $(seq 2299 2339); do
    icat carrier.img "$inode"
done
echo
# <REDACTED_FLAG>
```

### exploitation: Exploitation (command 2)

icat extracts a file by inode. Read the in-window inodes in ascending order and concatenate their single bytes (solve_carrier.sh): The recovered bytes start 4e 75 6c 6c = Null and continue one character at a time to the closing brace. Verify:

```bash
./verify '<REDACTED_FLAG>'
# CORRECT. carrier solved.
```

## Lessons Learned

- In ext-family filesystems the filename (directory entry) and the data
- Read the incident notes literally: "created" ≠ "deleted" ≠ "modified".
- A flag can be smeared across many tiny files; the carrier (the files) is

## Source

- Repository: `hax1ng/null-origin-ctf-2026`
- Path: `forensics/18-carrier/README.md`
- Commit: `57584281593077d9fa43d9607d8e3ee7b9d4030a`
- URL: https://github.com/hax1ng/null-origin-ctf-2026/blob/57584281593077d9fa43d9607d8e3ee7b9d4030a/forensics/18-carrier/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
