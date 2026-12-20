# Fallen Leaf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2566AE535973568`
> Repository: anousheh-qureshi/secleaf-2026-writeups
> Original path: forensics/fallen-leaf.md
> Source: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/forensics/fallen-leaf.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Decompress the archive: The output confirms an 8 MB ext4 filesystem. Using debugfs (rdump), we extract the filesystem tree for inspection without requiring root privileges:

## Concept

Decompress the archive: The output confirms an 8 MB ext4 filesystem. Using debugfs (rdump), we extract the filesystem tree for inspection without requiring root privileges:

## Objective

Reproduce the documented solution for Fallen Leaf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extraction
- 1. Extraction (command 2)
- 1. Extraction (command 3)
- 2. Lingering inside files and directories

## Tools

python, file, openssl

## Phases

### exfiltration: 1. Extraction

Decompress the archive: The output confirms an 8 MB ext4 filesystem. Using debugfs (rdump), we extract the filesystem tree for inspection without requiring root privileges:

```bash
xz -d -k leafdisk.img.xz
file leafdisk.img
```

**Expected:** output confirms an 8 MB ext4 filesystem.

### exfiltration: 1. Extraction (command 2)

Decompress the archive: The output confirms an 8 MB ext4 filesystem. Using debugfs (rdump), we extract the filesystem tree for inspection without requiring root privileges:

Documented artifact:
leafdisk.img: Linux rev 1.0 ext4 filesystem data, UUID=d42cc5cc-ab0c-4482-ab31-079521d2209f, volume name "LEAFDISK"

**Expected:** output confirms an 8 MB ext4 filesystem.

### exfiltration: 1. Extraction (command 3)

Decompress the archive: The output confirms an 8 MB ext4 filesystem. Using debugfs (rdump), we extract the filesystem tree for inspection without requiring root privileges:

```bash
mkdir -p extracted
debugfs -R "rdump / extracted" leafdisk.img
```

**Expected:** output confirms an 8 MB ext4 filesystem.

### analysis: 2. Lingering inside files and directories

Seeing the extracted user profile (/home/leaf) shows the user's documents and various fake flags planted to mislead participants.

```bash
ls -la
cd Documents
cat flag.txt
echo U2VjTGVhZntiNHNoX2gxc3QwcnlfbDEzc30= | base64 -d
cd ~/.cache
for f in k_*.txt; do gzip -N $f; done   # rotate keys
openssl enc -aes-256-cbc -pbkdf2 -iter 100000 -salt -in harvest.txt -out Documents/harvest.enc -pass file:.cache/k_active
shred -u harvest.txt
rm -f .cache/k_*
history -c
```

**Expected:** shows the user's documents and various fake flags planted to mislead participants.

### analysis: Identified Decoys

Going through documents/notes.txt. We can see there is a file saying: Rotating keys again. Active key is the one whose sha256 is d389cee5d239c721a5c0967d956d0826d182ca3f537a6f45b5ba40386c0a4c55 Wrote it in gz form to rotate; cleaned up after. The bash history showed that: 1. Candidate keys k_*.txt were compressed with gzip -N. 2. The active key .cache/k_active was used to encrypt harvest.txt to Documents/harvest.enc via OpenSSL: Cipher: aes-256-cbc Key derivation: pbkdf2 Iterations: 100000 3. ha

```bash
debugfs -R "lsdel" leafdisk.img
```

**Expected:** showed that: 1.

### analysis: Identified Decoys (command 2)

Going through documents/notes.txt. We can see there is a file saying: Rotating keys again. Active key is the one whose sha256 is d389cee5d239c721a5c0967d956d0826d182ca3f537a6f45b5ba40386c0a4c55 Wrote it in gz form to rotate; cleaned up after. The bash history showed that: 1. Candidate keys k_*.txt were compressed with gzip -N. 2. The active key .cache/k_active was used to encrypt harvest.txt to Documents/harvest.enc via OpenSSL: Cipher: aes-256-cbc Key derivation: pbkdf2 Iterations: 100000 3. ha

Documented artifact:
Inode  Owner  Mode    Size      Blocks   Time deleted
    24      0 100644     62      1/     1 Mon Oct 19 21:06:52 2026
    25      0 100644     65      1/     1 Mon Oct 19 21:06:52 2026
    26      0 100644     66      1/     1 Mon Oct 19 21:06:52 2026
    27      0 100644     63      1/     1 Mon Oct 19 21:06:52 2026
    34      0 100644     40      1/     1 Mon Oct 19 21:06:52 2026
5 deleted inodes found.

**Expected:** showed that: 1.

### analysis: Identified Decoys (command 3)

Going through documents/notes.txt. We can see there is a file saying: Rotating keys again. Active key is the one whose sha256 is d389cee5d239c721a5c0967d956d0826d182ca3f537a6f45b5ba40386c0a4c55 Wrote it in gz form to rotate; cleaned up after. The bash history showed that: 1. Candidate keys k_*.txt were compressed with gzip -N. 2. The active key .cache/k_active was used to encrypt harvest.txt to Documents/harvest.enc via OpenSSL: Cipher: aes-256-cbc Key derivation: pbkdf2 Iterations: 100000 3. ha

```python
import hashlib
hashlib.sha256(b"Phl03m-X7lem-Fl0w-90").hexdigest()
# 'd389cee5d239c721a5c0967d956d0826d182ca3f537a6f45b5ba40386c0a4c55'
```

**Expected:** showed that: 1.

## Source

- Repository: `anousheh-qureshi/secleaf-2026-writeups`
- Path: `forensics/fallen-leaf.md`
- Commit: `8bdbec0f3c0b61d662dda69300d73599116a44f1`
- URL: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/forensics/fallen-leaf.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
