# garden

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E10DBB942383ACF6`
> Repository: dicegang/dicectf-quals-2026-challenges
> Original path: pwn/garden/README.md
> Source: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/pwn/garden/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `ret2libc`
**Platform:** Dicectf Quals 2026 Challenges
**Difficulty:** 

## Description

The null pointer (which can be obtained from reading a reference from an unintialized array) isn't explicitly checked in the VM; it is a valid heap address which should read zero bytes. The VM type confuses it as a zero-length num array. If the mark_reachable gc function is changed so that it only checks if the pointer is null for recursive calls and not at the beginning of the function, then a nullpointer on the stack will be added as a root and included in the heap compaction. This will lead to a placement error when compacting the heap; when finding a new location for the 4-byte null object, it might actually cause other objects in the heap to relocate upwards, corrupting the start of oth

## Concept

The null pointer (which can be obtained from reading a reference from an unintialized array) isn't explicitly checked in the VM; it is a valid heap address which should read zero bytes. The VM type confuses it as a zero-length num array. If the mark_reachable gc function is changed so that it only checks if the pointer is null for recursive calls and not at the beginning of the function, then a nullpointer on the stack will be added as a root and included in the heap compaction. This will lead to a placement error when compacting the heap; when finding a new location for the 4-byte null object, it might actually cause other objects in the heap to relocate upwards, corrupting the start of oth

## Objective

Reproduce the documented solution for garden and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Important Bugs
- Exploit
- Exploit (command 2)
- Exploit (command 3)

## Tools

gdb

## Phases

### analysis: Important Bugs

The null pointer (which can be obtained from reading a reference from an unintialized array) isn't explicitly checked in the VM; it is a valid heap address which should read zero bytes. The VM type confuses it as a zero-length num array. If the mark_reachable gc function is changed so that it only checks if the pointer is null for recursive calls and not at the beginning of the function, then a nullpointer on the stack will be added as a root and included in the heap compaction. This will lead t

**Expected:** [uint16_t][uint16_t][     uint32_t     ][uint16_t][uint16_t] (more data...)
[ length ][mrk_word][        a         ][ length ][mrk_word] (w, x, y, z)

### exploitation: Exploit

We can leak a memmapped address by requesting a large off-heap object: using an offset: 0x7ffe1a7878c8 - 0x00007ffe1a787a28 = -0x160 from the environ pointer.

```py
push_literal_arr(asm, [0x100000])
asm.append(NEW_OFFHEAP_OBJ)
```

### exploitation: Exploit (command 2)

We can leak a memmapped address by requesting a large off-heap object: using an offset: 0x7ffe1a7878c8 - 0x00007ffe1a787a28 = -0x160 from the environ pointer.

Documented artifact:
0x7009dfdff010 - 0x10 + (0x7ffff7c00000 - 0x7ffef77ff000)
= 0x700ae0200000
0x700ae0200000  /usr/lib/x86_64-linux-gnu/libc.so.6

### exploitation: Exploit (command 3)

We can leak a memmapped address by requesting a large off-heap object: using an offset: 0x7ffe1a7878c8 - 0x00007ffe1a787a28 = -0x160 from the environ pointer.

Documented artifact:
0x700ae040ad58 - 0x700ae0200000
= 0x20ad58

## Source

- Repository: `dicegang/dicectf-quals-2026-challenges`
- Path: `pwn/garden/README.md`
- Commit: `308891d205d5d16329b0c0e888f430f73b35d54b`
- URL: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/pwn/garden/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
