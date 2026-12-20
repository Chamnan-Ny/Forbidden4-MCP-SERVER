# SECCON CTF 2014: Decrypt it (Easy)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A40A1D3DB4C47FA5`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/decrypt-it-easy/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/decrypt-it-easy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

Public seccon ctf 2014 write-up for SECCON CTF 2014: Decrypt it (Easy).

## Concept

Public seccon ctf 2014 write-up for SECCON CTF 2014: Decrypt it (Easy).

## Objective

Reproduce the documented solution for SECCON CTF 2014: Decrypt it (Easy) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

(TODO)

```bash
unzip crypt1.zip
Archive:  crypt1.zip
  inflating: ecrypt1.bin
  inflating: rnd
  inflating: readme.txt

cat readme.txt
./rnd crypt1.png ecrypt1.bin

file rnd
rnd: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, stripped
```

### analysis: Write-up

(TODO)

```bash
unzip c2.zip
Archive:  c2.zip
   creating: crypt2/
  inflating: crypt2/E
  inflating: crypt2/eflag.bin
  inflating: crypt2/readme.txt

cat crypt2/readme.txt
./E 1 69219086192344 flag.png eflag.bin

file crypt2/E
crypt2/E: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, stripped
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/decrypt-it-easy/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/decrypt-it-easy/README.md
- Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/decrypt-it-hard/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
