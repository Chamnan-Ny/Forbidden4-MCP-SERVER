# 31-driftwood

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9565386213D77DB0`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/31-driftwood.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/31-driftwood.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

driftwood.png — 534,120 B. An RGBA PNG, 900x620, of a procedurally synthesized photographic plate: winding gear over a colliery yard, with film grain, a vignette, and scratch dust. Everything after the IEND chunk is an appended ZIP archive, so the file is simultaneously a valid PNG and a valid ZIP. plate-card.txt — the plate room's index card. This is the single most important document on the entire chain, and it's deliberately parked on the easiest stage. description.txt — story only, no hints.

## Concept

driftwood.png — 534,120 B. An RGBA PNG, 900x620, of a procedurally synthesized photographic plate: winding gear over a colliery yard, with film grain, a vignette, and scratch dust. Everything after the IEND chunk is an appended ZIP archive, so the file is simultaneously a valid PNG and a valid ZIP. plate-card.txt — the plate room's index card. This is the single most important document on the entire chain, and it's deliberately parked on the easiest stage. description.txt — story only, no hints.

## Objective

Reproduce the documented solution for 31-driftwood and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The break
- Solve

## Tools

python, strings, file, binwalk, exiftool, zsteg

## Phases

### analysis: The break

1. binwalk driftwood.png / strings finds an appended ZIP after IEND. Extract it, read shingle.txt. Candidate 1 — not inside a container. 2. exiftool driftwood.png surfaces the tEXt Comment. Candidate 2 — not inside a container, and the prefix is NullOrigin, not Null0rigin. 3. zsteg -a driftwood.png reports the red-plane, row-major run first. Candidate 3 — not inside a container. 4. Read plate-card.txt. None of the above begins with PL8 and none has a check over it. Keep reading the zsteg output.

```python
a = numpy.asarray(PIL.Image.open("driftwood.png"))[:, :, 3]
H, W = a.shape
bits = [int(a[y, x] & 1) for x in range(W) for y in range(H)]
raw = bytes_from_bits(bits)
assert raw[:3] == b"PL8"
# length u16 LE at [4:6], crc32 u32 LE at [6:10], payload follows
```

**Expected:** output.

### exploitation: Solve

solve.py performs the extraction from the shipped bytes only and prints the recovered flag and share. It also confirms mechanically that a *row-major* read of the same alpha plane does not validate — so the write-up's claim about read order is checked, not just asserted — and pulls all three decoys, confirming each one fails the container check.

```bash
python3 solve.py
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/31-driftwood.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/31-driftwood.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
