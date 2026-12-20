# NullOrigin Stego Chain — 31-driftwood

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57BB5720D962F318`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/NullOrigin-2026/Steganography/nullorigin_31_driftwood.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/NullOrigin-2026/Steganography/nullorigin_31_driftwood.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** CTF Archive
**Difficulty:** 

## Description

driftwood.png — 900x620 8-bit RGBA PNG (534120 bytes) plate-card.txt — keeper's index card describing the "works entry" framing format description.txt — empty

## Concept

zsteg triage surfaced three candidate payloads: 1. 393 bytes appended after IEND — a ZIP containing single.txt and sleeve4/.keep. Decoy. 2. PNG meta Comment: recovered from the shingle, sleeve 4 - <REDACTED_FLAG>. Decoy — wrong flag format (capital O in Origin) and no works stamp. 3. Red channel LSB (row-major): <REDACTED_FLAG>. Matches flag format but has no PL8 stamp → per the keeper, this is handwriting. Decoy. The real payload must be a valid works entry. Brute-forced every channel (R/G/B/A), bit plane (1-8), bit order (LSB/MSB), and scan direction (xy/yx) for the PL8 magic using numpy packbits: Hit: alpha channel, bit 0 (LSB), column-majo

## Objective

Reproduce the documented solution for NullOrigin Stego Chain — 31-driftwood and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- Analysis
- Exploit
- Flag

## Tools

strings, file, zsteg

## Phases

### recon: Recon

The chain README: 8 stages (31-driftwood → 38-quietus), each stage's flag is the key to the next. No verify binary; wrong key gives no signal. Keep untouched copies (SHA256SUMS). The plate-card is the instruction sheet for this room. It defines the works entry format used by the plate room: The check is "the ordinary one" — CRC32. The keeper warns: if extracted data does not begin with the stamp and the check does not validate, it is "somebody's handwriting" (a decoy), and "some of it was left t

Documented artifact:
PL8     works stamp, three characters
.       one character, the issue of the stamp
..      the length of the entry, two characters, low first
....    a check over the entry, four characters, low first
....    the entry itself

### analysis: Analysis

zsteg triage surfaced three candidate payloads: 1. 393 bytes appended after IEND — a ZIP containing single.txt and sleeve4/.keep. Decoy. 2. PNG meta Comment: recovered from the shingle, sleeve 4 - <REDACTED_FLAG>. Decoy — wrong flag format (capital O in Origin) and no works stamp. 3. Red channel LSB (row-major): <REDACTED_FLAG>. Matches flag format but has no PL8 stamp → per the keeper, this is handwriting. Decoy. The real payload must be a valid

**Expected:** 50 4c 38 01 3a 00 eb c2 a0 ba 4e 75 6c 6c 30 72 ...
P  L  8  .  :  .  .  .  .  .  N  u  l  l  0  r  ...

### exploitation: Exploit

Parse the works entry: Verify the check: CRC32(entry) = 0xBAA0C2EB — exact match. The entry is a genuine works entry. Entry content: The 9 trailing bytes after the closing brace are padding/forward hint — the flag text itself points at stage 32-safelight ("what the negative kept from the print" → negative.png / print.png).

Documented artifact:
<REDACTED_FLAG> 1f 9e 4c 1a f0 d3 b2 76 51

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Framed payload format: STAMP(3) + ISSUE(1) + LEN(2 LE) + CRC32(4 LE) + DATA is a self-validating container. The stamp + CRC32 gate separates real data from decoys — trust the frame, not the readable text.
- Column-major LSB: the payload was hidden in the alpha channel LSB read column-by-column (yx), which zsteg's default xy scans miss. Always brute-force channel × plane × order × direction.
- Decoy discipline: metadata comments and obvious LSB planes carried plausible-looking flags. The keeper's note was the key to knowing they were fake — read the flavor/documentation before trusting extracted strings.
- CRC32 as "the ordinary check": 4-byte little-endian check over the entry = CRC32. Any clerk (zlib) can run it.

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/NullOrigin-2026/Steganography/nullorigin_31_driftwood.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/NullOrigin-2026/Steganography/nullorigin_31_driftwood.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
