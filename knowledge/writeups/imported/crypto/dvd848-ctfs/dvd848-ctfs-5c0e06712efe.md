# Journey to the Center of the File

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EBC5D0F249CA8BD1`
> Repository: Dvd848/CTFs
> Original path: 2019_MITRE_CTF/Journey_to_the_Center_of_the_File.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_MITRE_CTF/Journey_to_the_Center_of_the_File.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2019 MITRE CTF
**Difficulty:** 

## Description

W(e( (h(a(v(e( (t(o( (g(o( (d(e(e(p(e(r))))))))))))))))))) A file was attached.

## Concept

W(e( (h(a(v(e( (t(o( (g(o( (d(e(e(p(e(r))))))))))))))))))) A file was attached.

## Objective

Reproduce the documented solution for Journey to the Center of the File and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, file

## Phases

### exploitation: Solution:

Let's inspect the file: Extract it and inspect the output: Extract that: We have a pattern here. Let's write a Python script to recursively extract any file we encounter: Running it produces:

```bash
# file flag
flag: bzip2 compressed data, block size = 400k
```

**Expected:** [...]
Processing 'flag_1551555318_new'
Processing 'flag'
Processing 'flag_1551555318~'
Processing 'flag_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new_1551555318~_1551555318_new'
<REDACTED_FLAG>

### exploitation: Solution: (command 2)

Let's inspect the file: Extract it and inspect the output: Extract that: We have a pattern here. Let's write a Python script to recursively extract any file we encounter: Running it produces:

```bash
root@kali:/media/sf_CTFs/mitre/Center_of_File# 7z x flag

7-Zip [64] 16.02 : Copyright (c) 1999-2016 Igor Pavlov : 2016-05-21
p7zip Version 16.02 (locale=en_IL,Utf16=on,HugeFiles=on,64 bits,1 CPU Intel(R) Core(TM) i5-4330M CPU @ 2.80GHz (306C3),ASM,AES-NI)

Scanning the drive for archives:
1 file, 4681715 bytes (4572 KiB)

Extracting archive: flag
--
Path = flag
Type = bzip2

Everything is Ok

Size:       4655443
Compressed: 4681715
root@kali:/media/sf_CTFs/mitre/Center_of_File# ls
flag  flag~
root@kali:/media/sf_CTFs/mitre/Center_of_File# file flag~
flag~: Zip archive data, at least v2.0 to extract
```

**Expected:** [...]
Processing 'flag_1551555318_new'
Processing 'flag'
Processing 'flag_1551555318~'
Processing 'flag_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new_1551555318~_1551555318_new'
<REDACTED_FLAG>

### exploitation: Solution: (command 3)

Let's inspect the file: Extract it and inspect the output: Extract that: We have a pattern here. Let's write a Python script to recursively extract any file we encounter: Running it produces:

```bash
root@kali:/media/sf_CTFs/mitre/Center_of_File# 7z x flag~

7-Zip [64] 16.02 : Copyright (c) 1999-2016 Igor Pavlov : 2016-05-21
p7zip Version 16.02 (locale=en_IL,Utf16=on,HugeFiles=on,64 bits,1 CPU Intel(R) Core(TM) i5-4330M CPU @ 2.80GHz (306C3),ASM,AES-NI)

Scanning the drive for archives:
1 file, 4655443 bytes (4547 KiB)

Extracting archive: flag~
--
Path = flag~
Type = zip
Physical Size = 4655443

Would you like to replace the existing file:
  Path:     ./flag
  Size:     4681715 bytes (4572 KiB)
  Modified: 2019-01-22 23:13:30
with the file from archive:
  Path:     flag
  Size:     4654627 bytes (4546 KiB)
  Modified: 2018-11-29 12:43:16
? (Y)es / (N)o / (A)lways / (S)kip all / A(u)to rename all / (Q)uit? u

Everything is Ok

Size:       4654627
Compressed: 4655443
root@kali:/media/sf_CTFs/mitre/Center_of_File# ls
flag  flag~  flag_1
root@kali:/media/sf_CTFs/mitre/Center_of_File# file flag_1
flag_1: bzip2 compressed data, block size = 400k
```

**Expected:** [...]
Processing 'flag_1551555318_new'
Processing 'flag'
Processing 'flag_1551555318~'
Processing 'flag_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new_1551555318~'
Processing 'flag_1551555318~_1551555318_new_1551555318~_1551555318~_1551555318~_1551555318_new_1551555318~_1551555318_new_1551555318~_1551555318_new'
<REDACTED_FLAG>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_MITRE_CTF/Journey_to_the_Center_of_the_File.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_MITRE_CTF/Journey_to_the_Center_of_the_File.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
