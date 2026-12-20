# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B2DE75AD2D8BD1E3`
> Repository: hackthebox/university-ctf-2025
> Original path: pwn/SHL337/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/pwn/SHL337/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

SHL337 ​ 4th Sept 2025 ​ Prepared By: w3th4nds ​ Challenge Author(s): w3th4nds ​ Difficulty: Very Easy ​ Classification: Official

## Concept

SHL337 ​ 4th Sept 2025 ​ Prepared By: w3th4nds ​ Challenge Author(s): w3th4nds ​ Difficulty: Very Easy ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic C and assembly.

## Tools

python, gdb, checksec, file

## Phases

### analysis: Protections 🛡️

As we can see: The program's interface The program is straight forward and tells us what we need to do: Make EBX register have the value 0x13370000 instead of 0x00001337. We see that EBX contains 0x00001337. We can simply shift left the last bytes to the upper ones, with the shl command. We use 16 because that's bits and not bytes!

```python
r.send(asm('shl ebx, 16; ret'))
```

**Expected:** We see that EBX contains 0x00001337.

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `pwn/SHL337/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/pwn/SHL337/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
