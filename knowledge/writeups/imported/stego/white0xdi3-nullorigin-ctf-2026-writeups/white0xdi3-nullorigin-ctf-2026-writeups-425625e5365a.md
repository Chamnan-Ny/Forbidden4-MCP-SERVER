# 36-winnow

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7FE5ED4AA111271C`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/36-winnow.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/36-winnow.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

sheet.png — 1,352,579 B. A 2048x1024 8-bit grayscale contact sheet: 64x32 = 2048 thumbnails, each exactly 32x32 with no gutter between them. Cell i = r*64 + c sits at rows r*32..r*32+31, columns c*32..c*32+31. Frames are procedural pithead plates and ledger scans. contact-sheet.txt — the sleeve document: states the cell pairing, the record construction in full, and what reading the sheet unsorted costs you. description.txt — story only, no hints.

## Concept

sheet.png — 1,352,579 B. A 2048x1024 8-bit grayscale contact sheet: 64x32 = 2048 thumbnails, each exactly 32x32 with no gutter between them. Cell i = r*64 + c sits at rows r*32..r*32+31, columns c*32..c*32+31. Frames are procedural pithead plates and ledger scans. contact-sheet.txt — the sleeve document: states the cell pairing, the record construction in full, and what reading the sheet unsorted costs you. description.txt — story only, no hints.

## Objective

Reproduce the documented solution for 36-winnow and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- Solve

## Tools

python, exiftool

## Phases

### analysis: The mechanism

This is Rivest's chaffing and winnowing, implemented literally rather than as an analogy. Every cell carries a record in the LSBs of its first 17 pixels, read row-major within the cell: pixel 0's LSB is the record's bit b, and pixels 1 through 16's LSBs form a 16-bit tag, MSB first. A record is wheat if and only if: where k = SHA-256(stage-35 flag), the ordinary chain key schedule. Cells go in pairs — pair j is cells 2j and 2j+1. For the payload-carrying pairs, exactly one of the two cells authe

Documented artifact:
tag == SHA-256( k || cell_index.to_bytes(2, "big") || bytes([b]) )[:2]

### exploitation: Solve

solve.py works from the shipped sheet.png and the stage-35 flag alone. It reads all 2048 records, winnows under the key, discovers the payload length itself rather than being told it, then prints the recovered flag and share, plus the naive unwinnowed read as a decoy.

```bash
python3 solve.py
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/36-winnow.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/36-winnow.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
