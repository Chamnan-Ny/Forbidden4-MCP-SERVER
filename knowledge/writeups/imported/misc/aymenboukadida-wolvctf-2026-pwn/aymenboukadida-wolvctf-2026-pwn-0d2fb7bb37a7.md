# Blue Market

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF2615195CEEBA99`
> Repository: AymenBoukadida/wolvctf-2026-pwn
> Original path: 01-blue-market/README.md
> Source: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/01-blue-market/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Wolvctf 2026 Pwn
**Difficulty:** 

## Description

checkout() reads 0x100 bytes into a 64-byte stack buffer. The extra bytes run past the buffer and overwrite the saved return address. We control where the program goes after checkout() ends.

## Concept

checkout() reads 0x100 bytes into a 64-byte stack buffer. The extra bytes run past the buffer and overwrite the saved return address. We control where the program goes after checkout() ends.

## Objective

Reproduce the documented solution for Blue Market and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

netcat

## Phases

### exploitation: Exploit

Send 0x40 filler bytes, 8 bytes for saved RBP, then a ROP chain. pop rdi; ret sets rdi = 0xc0ffee. One ret fixes stack alignment. managerOverride then prints the flag. That function only decrypts "flag.txt" correctly when rdi == 0xc0ffee.

**Expected:** 'A' * 0x40
'B' * 8
0x401182   pop rdi; ret
0xc0ffee
0x401183   ret
0x401184   managerOverride

## Source

- Repository: `AymenBoukadida/wolvctf-2026-pwn`
- Path: `01-blue-market/README.md`
- Commit: `2de6d96e78af4891940332612d4f21b1dd64ed49`
- URL: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/01-blue-market/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
