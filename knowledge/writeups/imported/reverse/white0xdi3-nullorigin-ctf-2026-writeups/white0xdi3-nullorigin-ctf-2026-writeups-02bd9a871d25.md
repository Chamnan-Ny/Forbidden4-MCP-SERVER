# 22-dovetail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-372A6F9FA214170D`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: rev/22-dovetail.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/rev/22-dovetail.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

This binary has three PT_LOAD segments. Two of them map file offset 0x1000 to virtual addresses 0x500000 and 0x600000 — and a .rodata section header *lies*, claiming that 0x600000 is backed by file data at offset 0x2000. That lie is real bytes in the file, at offset 0xb8b20 (119,804 bytes), covered by no PT_LOAD — verified against the program header table, not assumed. The kernel has never read it. Following the header (as readelf -S, objdump, and most decompilers do by default) gets you a complete, fully baked, full-rank 328×328 system — a clean elimination with no execution needed, landing on a valid, wrong flag. The lie doesn't just pick which string you decode; it picks which entire casc

## Concept

A lying section header used against the tools that trust it. Elf64_Shdr.sh_offset was rewritten so readelf -S/decompilers see a perfectly formed, plausible decoy region that the kernel never maps. A container-format bait. The PNG's own chunk structure carries fake, parseable chunks with valid-looking metadata and deliberately invalid CRCs — folded in as data, not an error, so naive parsing "succeeds" into a wrong answer. Opaque predicate on SHA-256 between the walk and the matrix build, which stalls symbolic execution the same way as on 21-cinder. Debugger-aware tamper trace (L5). As on 21-cinder, this cuts both ways: a player confirming their own correct flag under gdb will be told it's wro

## Objective

Reproduce the documented solution for 22-dovetail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- The break

## Tools

python, gdb, objdump, file, hashcat

## Phases

### analysis: The mechanism

This binary has three PT_LOAD segments. Two of them map file offset 0x1000 to virtual addresses 0x500000 and 0x600000 — and a .rodata section header *lies*, claiming that 0x600000 is backed by file data at offset 0x2000. That lie is real bytes in the file, at offset 0xb8b20 (119,804 bytes), covered by no PT_LOAD — verified against the program header table, not assumed. The kernel has never read it. Following the header (as readelf -S, objdump, and most decompilers do by default) gets you a compl

Documented artifact:
A1.x1 = b1  ->  seed(A2)  ->  ...  ->  A5.x5 = b5,   x5 = flag

### analysis: The break

readelf -l (program headers, what the kernel honours) against readelf -S (section headers, what most tools read) immediately exposes the lie. Follow the program headers, reproduce the two walks to recover A1/A2, and chain through L3–L5 the same way as the sibling stages. Layer 3's key is derived from the *output* of sha512crypt, never the plaintext password: <REDACTED_SECRET> contractor · base token: <REDACTED_SECRET> (audited absent from rockyou) · seam: 41 · shot: 009 → password Shuffl3br1dg341009# The vocab

```bash
hashcat -a 6 -m 1800 dovetail.shadow vocab.txt '41?d?d?d?1' \
        -1 '!@#$%&' -j 'c sa4 se3 si1 so0 ss5' -w 4 --hwmon-temp-abort 95
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `rev/22-dovetail.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/rev/22-dovetail.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
