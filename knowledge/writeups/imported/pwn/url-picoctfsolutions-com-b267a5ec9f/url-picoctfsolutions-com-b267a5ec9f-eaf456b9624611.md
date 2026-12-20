# vr-school picoMini by redpwn Solution - picomini by redpwn vr school

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED9E5A3F38953827`
> Repository: url/picoctfsolutions-com-b267a5ec9f
> Original path: https://picoctfsolutions.com/picomini-by-redpwn-vr-school
> Source: https://picoctfsolutions.com/picomini-by-redpwn-vr-school
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A glibc heap challenge built around a 0x18-byte 'student' record. Freeing a student leaves a dangling global pointer, and reallocating a same-size 'name' buffer lands on top of the freed student. That overlap lets you forge a student with attacker-controlled pointers: an arbitrary read for the libc leak, then tcache poisoning onto the stack for a syscall ROP that reads the flag.

## Concept

A glibc heap challenge built around a 0x18-byte 'student' record. Freeing a student leaves a dangling global pointer, and reallocating a same-size 'name' buffer lands on top of the freed student. That overlap lets you forge a student with attacker-controlled pointers: an arbitrary read for the libc leak, then tcache poisoning onto the stack for a syscall ROP that reads the flag.

## Objective

Apply the documented picomini by redpwn vr school technique when a challenge shows the same pattern.

## Prerequisites

- pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A glibc heap challenge built around a 0x18-byte 'student' record. Freeing a student leaves a dangling global pointer, and reallocating a same-size 'name' buffer lands on top of the
- picomini by redpwn vr school

## Tools

netcat, checksec, file

## Phases

### analysis: Recognize picomini by redpwn vr school

A glibc heap challenge built around a 0x18-byte 'student' record. Freeing a student leaves a dangling global pointer, and reallocating a same-size 'name' buffer lands on top of the freed student. That overlap lets you forge a student with attacker-controlled pointers: an arbitrary read for the libc leak, then tcache poisoning onto the stack for a syscall ROP that reads the flag.

### exploitation: picomini by redpwn vr school

Apply the documented picomini by redpwn vr school technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=vr-school

### analysis: picomini by redpwn vr school (implementation 2)

Apply the documented picomini by redpwn vr school technique with challenge-specific parameters and inspect the result.

**Expected:** pwninit
 --bin
 vr-school
 --libc
 libc.so.6

### analysis: picomini by redpwn vr school (implementation 3)

Apply the documented picomini by redpwn vr school technique with challenge-specific parameters and inspect the result.

```bash
nc
```

## Source

- Repository: `url/picoctfsolutions-com-b267a5ec9f`
- Path: `https://picoctfsolutions.com/picomini-by-redpwn-vr-school`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-redpwn-vr-school

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
