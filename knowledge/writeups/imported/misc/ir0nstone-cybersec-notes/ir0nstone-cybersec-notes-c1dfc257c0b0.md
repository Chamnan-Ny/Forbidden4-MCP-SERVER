# Unlink Exploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30E32B46A0B7E6BE`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/heap/unlink-exploit.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/heap/unlink-exploit.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

When a chunk is removed from a bin, unlink() is called on the chunk. The unlink macro looks like this: Note how fd and bk are written to location depending on fd and bk- if we control both fd and bk, we can get an _arbitrary write_. Consider the following example: We want to write the value 0x1000000c to 0x5655578c. If we had the ability to create a fake free chunk, we could choose the values for fd and bk. In this example, we would set fd to 0x56555780 \(bear in mind the first 0x8 bytes in 32-bit would be for the metadata, so P->fd is actually 8 bytes off P and P->bk is 12 bytes off\) and bk to 0x10000000. Then when we unlink() this fake chunk, the process is as follows: This may seem like a _lot_ to take in. It's a lot of seemingly random numbers. What you need to understand is P->fd just means _8 bytes off P_ and P->bk just means _12 bytes off P_. If you imagine the chunk looking like

## Concept

When a chunk is removed from a bin, unlink() is called on the chunk. The unlink macro looks like this: Note how fd and bk are written to location depending on fd and bk- if we control both fd and bk, we can get an _arbitrary write_. Consider the following example: We want to write the value 0x1000000c to 0x5655578c. If we had the ability to create a fake free chunk, we could choose the values for fd and bk. In this example, we would set fd to 0x56555780 \(bear in mind the first 0x8 bytes in 32-bit would be for the metadata, so P->fd is actually 8 bytes off P and P->bk is 12 bytes off\) and bk to 0x10000000. Then when we unlink() this fake chunk, the process is as follows: This may seem like a _lot_ to take in. It's a lot of seemingly random numbers. What you need to understand is P->fd just means _8 bytes off P_ and P->bk just means _12 bytes off P_. If you imagine the chunk looking like

## Objective

Reproduce the documented solution for Unlink Exploit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Protections

## Phases

### analysis: Protections

More modern libc versions have a different version of the unlink macro, which looks like this: Here unlink() check the bk pointer of the forward chunk and the fd pointer of the backward chunk and makes sure they point to P, which is unlikely if you fake a chunk. This quite significantly restricts where we can write using unlink.

```c
FD = P->fd;
BK = P->bk;

if (__builtin_expect (FD->bk != P || BK->fd != P, 0))
    malloc_printerr (check_action, "corrupted double-linked list", P, AV);
else {
    FD->bk = BK;
    BK->fd = FD;
}
```

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/heap/unlink-exploit.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/heap/unlink-exploit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
