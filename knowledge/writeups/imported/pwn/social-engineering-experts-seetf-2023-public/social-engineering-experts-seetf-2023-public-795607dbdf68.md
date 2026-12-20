# Shellcode As A Service

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49949DBA2B183409`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/pwn/MmapNote/readme.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/MmapNote/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

I made a basic note program but with sandbox. And no more chunk for house of xxx. Can you still get the flag?

## Concept

I made a basic note program but with sandbox. And no more chunk for house of xxx. Can you still get the flag?

## Objective

Reproduce the documented solution for Shellcode As A Service and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

There is a bof in line 139 of chall.c: but we have to get the canary first. In writeNote() if we make size[idx] more than 0x1000, it will return but still store it in the array. So in readNote() we can read more than 0x1000 bytes. We will create new note until mmap return a region that right before the region of canary. Then we can leak the canary and build ROP chain. Before main() return, it call filter() to kill bad system call. We can only use open, write, mmap. So we have to use mmap to read

```c
char buf[16];
    while (check)
    {
        menu();
        read(0, buf, 160);
```

**Expected:** return but still store it in the array.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/pwn/MmapNote/readme.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/MmapNote/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
