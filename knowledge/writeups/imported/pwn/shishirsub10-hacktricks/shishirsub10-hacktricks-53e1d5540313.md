# First Fit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DAD1EB4A70555DEF`
> Repository: shishirsub10/hacktricks
> Original path: binary-exploitation/libc-heap/use-after-free/first-fit.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/libc-heap/use-after-free/first-fit.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Unknown
**Difficulty:** 

## Description

When you free memory in a program using glibc, different "bins" are used to manage the memory chunks. Here's a simplified explanation of two common scenarios: unsorted bins and fastbins.

## Concept

When you free memory in a program using glibc, different "bins" are used to manage the memory chunks. Here's a simplified explanation of two common scenarios: unsorted bins and fastbins.

## Objective

Reproduce the documented solution for First Fit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Unsorted Bins
- Fastbins

## Phases

### analysis: Unsorted Bins

When you free a memory chunk that's not a fast chunk, it goes to the unsorted bin. This bin acts like a list where new freed chunks are added to the front (the "head"). When you request a new chunk of memory, the allocator looks at the unsorted bin from the back (the "tail") to find a chunk that's big enough. If a chunk from the unsorted bin is bigger than what you need, it gets split, with the front part being returned and the remaining part staying in the bin. Example: You allocate 300 bytes (

```c
char *a = malloc(300);
char *b = malloc(250);
free(a);
char *c = malloc(250);
```

**Expected:** returned and the remaining part staying in the bin.

### analysis: Fastbins

Fastbins are used for small memory chunks. Unlike unsorted bins, fastbins add new chunks to the head, creating a last-in-first-out (LIFO) behavior. If you request a small chunk of memory, the allocator will pull from the fastbin's head. Example: You allocate four chunks of 20 bytes each (a, b, c, d). When you free them in any order, the freed chunks are added to the fastbin's head. If you then request a 20-byte chunk, the allocator will return the most recently freed chunk from the head of the f

```c
char *a = malloc(20);
char *b = malloc(20);
char *c = malloc(20);
char *d = malloc(20);
free(a);
free(b);
free(c);
free(d);
a = malloc(20);   // d
b = malloc(20);   // c
c = malloc(20);   // b
d = malloc(20);   // a
```

**Expected:** return the most recently freed chunk from the head of the fastbin.

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `binary-exploitation/libc-heap/use-after-free/first-fit.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/libc-heap/use-after-free/first-fit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
