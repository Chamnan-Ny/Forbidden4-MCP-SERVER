# EKOPARTY PRE-CTF 2015: EKOGIFT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8663600411BFA87`
> Repository: ctfs/write-ups-2015
> Original path: ekoparty-pre-ctf-2015/rev/ekogift/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ekoparty-pre-ctf-2015/rev/ekogift/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ekoparty Pre CTF 2015
**Difficulty:** 

## Description

by polym Keywords: Windows PE32 We are given a PE 32bit Executable for Windows: We open it in radare2 and find an interesting String: Jumping to it and going to its xref, we land at the fcn.00401bf8 function, in which we see a cascade of cmp: Since the immediate values of each of these cmps are in the range of readable ASCII symbols, we write these hexadecimal bytes down, convert them back to readable ASCII characters and finally receive the flag: The flag is <REDACTED_FLAG>.

## Concept

by polym Keywords: Windows PE32 We are given a PE 32bit Executable for Windows: We open it in radare2 and find an interesting String: Jumping to it and going to its xref, we land at the fcn.00401bf8 function, in which we see a cascade of cmp: Since the immediate values of each of these cmps are in the range of readable ASCII symbols, we write these hexadecimal bytes down, convert them back to readable ASCII characters and finally receive the flag: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for EKOPARTY PRE-CTF 2015: EKOGIFT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, radare2

## Phases

### analysis: Write-up

by polym Keywords: Windows PE32 We are given a PE 32bit Executable for Windows: We open it in radare2 and find an interesting String: Jumping to it and going to its xref, we land at the fcn.00401bf8 function, in which we see a cascade of cmp: Since the immediate values of each of these cmps are in the range of readable ASCII symbols, we write these hexadecimal bytes down, convert them back to readable ASCII characters and finally receive the flag: The flag is <REDACTED_FLAG>.

```bash
file GIFT.exe
GIFT.exe: PE32 executable (console) Intel 80386 (stripped to external PDB), for MS Windows
```

**Expected:** [0x00401280]> iz
vaddr=0x00403000 paddr=0x00001400 ordinal=000 sz=14 len=13 section=.rdata type=ascii string=libgcj-13.dll
vaddr=0x0040300e paddr=0x0000140e ordinal=001 sz=20 len=19 section=.rdata type=ascii string=_Jv_RegisterClasses
vaddr=0x00403024 paddr=0x00001424 ordinal=002 sz=24 len=23 section=.rdata type=ascii string=Great! your flag is %s\n
[...]

### analysis: Write-up (command 2)

by polym Keywords: Windows PE32 We are given a PE 32bit Executable for Windows: We open it in radare2 and find an interesting String: Jumping to it and going to its xref, we land at the fcn.00401bf8 function, in which we see a cascade of cmp: Since the immediate values of each of these cmps are in the range of readable ASCII symbols, we write these hexadecimal bytes down, convert them back to readable ASCII characters and finally receive the flag: The flag is <REDACTED_FLAG>.

```bash
echo "454b4f7b746869735f69735f615f676966747d" | sed 's/\\x//g' | xxd -r -p && echo
<REDACTED_FLAG>
```

**Expected:** [0x00401280]> iz
vaddr=0x00403000 paddr=0x00001400 ordinal=000 sz=14 len=13 section=.rdata type=ascii string=libgcj-13.dll
vaddr=0x0040300e paddr=0x0000140e ordinal=001 sz=20 len=19 section=.rdata type=ascii string=_Jv_RegisterClasses
vaddr=0x00403024 paddr=0x00001424 ordinal=002 sz=24 len=23 section=.rdata type=ascii string=Great! your flag is %s\n
[...]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ekoparty-pre-ctf-2015/rev/ekogift/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ekoparty-pre-ctf-2015/rev/ekogift/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
