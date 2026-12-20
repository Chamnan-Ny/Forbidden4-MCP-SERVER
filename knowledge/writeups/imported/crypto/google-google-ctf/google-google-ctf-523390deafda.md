# GCTF'23 - ZIP (hard variant) (Crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D17BB9B5959FAE8C`
> Repository: google/google-ctf
> Original path: 2023/quals/crypto-ziphard/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/crypto-ziphard/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

Someone rolled their own implementation of PKZIP-compatible encryption to produce an encrypted ZIP file. The PKZIP-compatible cipher is old and known to be weak, but did the author leak sufficient information for you to decrypt the flag?

## Concept

Someone rolled their own implementation of PKZIP-compatible encryption to produce an encrypted ZIP file. The PKZIP-compatible cipher is old and known to be weak, but did the author leak sufficient information for you to decrypt the flag?

## Objective

Reproduce the documented solution for GCTF'23 - ZIP (hard variant) (Crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, strings, file

## Phases

### exploitation: Solution

Reviewing hard.py shows that is a pure Python implementation of a quite minimal ZIP archiver. The script takes three command line arguments: a password for PKZIP encryption, a file containing the flag, and an encrypted ZIP file to create. The script ensures that the flag begins with <REDACTED_FLAG>. Comparing the encryption algorithm to the PKWARE specification the implementation appears correct. In addition to encrypting flag.txt and placing it in the archive, the script also generates fou

```bash
tar zxf bkcrack-v1.5.0.tar.gz
cd bkcrack-1.5.0
patch -p1 < /path/to/bkcrack-1.5.0.patch
```

**Expected:** 16+0 records in
16+0 records out
16 bytes copied, 0.00018558 s, 86.2 kB/s
wanted crc = 3b3953bc
start value = 0
stop value = ffffffff
plaintext found: e2f2ba77
bkcrack 1.5.0 - 2023-06-23
[09:45:30] Attack on 4194304 Z values at index 6
Keys: 7796d1ea 96defd9f d7043705
91.9 % (3854234 / 4194304)
[10:59:39] Keys
7796d1ea 96defd9f d7043705

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/crypto-ziphard/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/crypto-ziphard/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
