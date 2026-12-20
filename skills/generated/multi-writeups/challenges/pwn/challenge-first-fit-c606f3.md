---
id: challenge-first-fit-c606f3
name: First Fit
description: When you free memory in a program using glibc, different "bins" are used to manage the memory chunks. Here's a simplified explanation of two common scenarios: unsorted bins and fastbins.
category: pwn
triggers: [first fit, heap_exploitation, unknown, first, fit]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-53e1d5540313
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# First Fit

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-53e1d5540313.json` (`TECH-DAD1EB4A70555DEF`)
**Source validation:** `imported`

## When to use

- First Fit
- heap_exploitation
- Unknown

## Steps

### 1. Unsorted Bins

When you free a memory chunk that's not a fast chunk, it goes to the unsorted bin. This bin acts like a list where new freed chunks are added to the front (the "head"). When you request a new chunk of memory, the allocator looks at the unsorted bin from the back (the "tail") to find a chunk that's big enough. If a chunk from the unsorted bin is bigger than what you need, it gets split, with the front part being returned and the remaining part staying in the bin. Example: You allocate 300 bytes (

```bash
char *a = malloc(300);
char *b = malloc(250);
free(a);
char *c = malloc(250);
```

**Expected:** returned and the remaining part staying in the bin.

### 2. Fastbins

Fastbins are used for small memory chunks. Unlike unsorted bins, fastbins add new chunks to the head, creating a last-in-first-out (LIFO) behavior. If you request a small chunk of memory, the allocator will pull from the fastbin's head. Example: You allocate four chunks of 20 bytes each (a, b, c, d). When you free them in any order, the freed chunks are added to the fastbin's head. If you then request a 20-byte chunk, the allocator will return the most recently freed chunk from the head of the f

```bash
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

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
