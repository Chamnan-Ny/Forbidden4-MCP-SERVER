# Juniors CTF 2016 : lost-code-100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31AA8B400A905AA8`
> Repository: ctfs/write-ups-2016
> Original path: juniors-ctf-2016/brute-force/lost-code-100/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/juniors-ctf-2016/brute-force/lost-code-100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Juniors CTF 2016
**Difficulty:** 

## Description

Public juniors ctf 2016 write-up for Juniors CTF 2016 : lost-code-100.

## Concept

Public juniors ctf 2016 write-up for Juniors CTF 2016 : lost-code-100.

## Objective

Reproduce the documented solution for Juniors CTF 2016 : lost-code-100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, file

## Phases

### analysis: Write-up

by circleous By finding which byte is true(on)..

```bash
file LosT.x64
LosT.x64: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, not stripped
```

### analysis: Write-up (command 2)

by circleous By finding which byte is true(on)..

Documented artifact:
% ./LosT.x64
This is a safe bruteforcer Lost. Try to guess (32*[0-9a-f]:
Success -- 1; Fail --0
Options
-b, start bruteforce
-h, show this help
Example: ./LosT -b 0123456789abcdef0123456789abcdef

### analysis: Write-up (command 3)

by circleous By finding which byte is true(on)..

Documented artifact:
key    "                                "

test   :88888888888888888888888888888888
result :00000011100000000010000000000001
              ^^^         ^            ^
key	   "      888         8            8"

test   :aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
result :00000000010000000001100000001000
                 ^         ^^       ^
key	   "      888a        8aa       a  8"
.....

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `juniors-ctf-2016/brute-force/lost-code-100/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/juniors-ctf-2016/brute-force/lost-code-100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
