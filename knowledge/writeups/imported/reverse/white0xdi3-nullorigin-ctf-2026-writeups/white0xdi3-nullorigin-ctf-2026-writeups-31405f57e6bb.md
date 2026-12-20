# 23-quicklime

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8118374772A35C10`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: rev/23-quicklime.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/rev/23-quicklime.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Five chained GF(2) systems, the same cascade shape as 21-cinder and 22-dovetail: What's unique to this stage is *what gets measured*. All five layers share one theme — the machine's actual floating-point arithmetic disagreeing with "the mathematics" — and each is a different flavor of that disagreement: Every layer narrows its result to an IEEE double and keeps the last eleven bits of the mantissa (0–2047) as an index into reduction_tables.bin — 2048 slots of 140 KiB each (280 MB shipped). The slot at that index is SHA-256'd into the layer's 32-byte seed material. The arithmetic result itself never has to be secret: <REDACTED_SECRET> "index 364" into the right 32 bytes requires the actual shipped tabl

## Concept

Correctness is the trap. Every decoy is the mathematically *right* answer under standard IEEE-754 semantics — a solver who "fixes" what looks like a bug (e.g. FSIN on a huge argument, or a supposedly-buggy double rounding) has already lost. A dependency on real silicon. L1 keys on the x87 FSIN result for a large argument (specified by a 66-bit pi constant both Intel and AMD implement), and L2/L4 key on the x87 80-bit datapath — an architectural assumption, not a portability bug, recorded rather than hidden. No anti-debug on this stage, deliberately. Unlike its neighbors, none of quicklime's five sources observe the debugger at all — this stage is the one place on the board where running unde

## Objective

Reproduce the documented solution for 23-quicklime and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- The break

## Tools

python, gdb, file, hashcat

## Phases

### analysis: The mechanism

Five chained GF(2) systems, the same cascade shape as 21-cinder and 22-dovetail: What's unique to this stage is *what gets measured*. All five layers share one theme — the machine's actual floating-point arithmetic disagreeing with "the mathematics" — and each is a different flavor of that disagreement: Every layer narrows its result to an IEEE double and keeps the last eleven bits of the mantissa (0–2047) as an index into reduction_tables.bin — 2048 slots of 140 KiB each (280 MB shipped). The s

Documented artifact:
A1.x1 = b1  ->  seed(A2)  ->  ...  ->  A5.x5 = b5,   x5 = flag

### analysis: The break

Both arms of all five divergences have to be run on real hardware — there is no portable IEEE library that reproduces FSIN's behavior on a huge argument, x87's 80-bit precision-control field, or MXCSR's flush behavior. The reference implementation reaches these through mmap'd machine-code stubs called via ctypes (CPython has no 80-bit float type and no way to touch the FPU control word directly), cross-checked against equivalent inline-asm in C. Layer 3's fma operands are derived from the *outpu

```bash
hashcat -a 6 -m 1800 quicklime.shadow vocab.txt 14?d?d?d?1 -1 !@#$%& -j ^-^k^l -w 4 --hwmon-temp-abort 95
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `rev/23-quicklime.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/rev/23-quicklime.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
