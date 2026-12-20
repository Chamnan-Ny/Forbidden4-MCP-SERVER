# 38-quietus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0BAAC0B0EB7ABDE`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/38-quietus.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/38-quietus.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

quietus.png — 49,917 B. 8-bit grayscale, 320x240, a plate quantized onto a 13-level grey ladder. One IDAT chunk, nothing after IEND. Critically, the zlib stream inside that IDAT was not written by a normal compressor: it's a single DEFLATE block, fixed-Huffman coding, and every row uses filter type 0. press-notes.txt — the composing room's note; the only place the extraction rule is stated. description.txt — the line quoted above, plus the flag format.

## Concept

quietus.png — 49,917 B. 8-bit grayscale, 320x240, a plate quantized onto a 13-level grey ladder. One IDAT chunk, nothing after IEND. Critically, the zlib stream inside that IDAT was not written by a normal compressor: it's a single DEFLATE block, fixed-Huffman coding, and every row uses filter type 0. press-notes.txt — the composing room's note; the only place the extraction rule is stated. description.txt — the line quoted above, plus the flag format.

## Objective

Reproduce the documented solution for 38-quietus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- Solve

## Tools

python, strings, file, pngcheck

## Phases

### analysis: The mechanism

Nothing is hidden in the pixels at all. The message is which DEFLATE token the encoder chose at every point where two different, byte-identical encodings were both available. The filtered scanline stream — 240 rows of one filter byte plus 320 samples each, 77,040 bytes total — is what DEFLATE actually compresses. Because every filter byte is 0, the filter-byte channel that stage 37 used is deliberately left empty here; those bytes are still ordinary *positions* in the stream, and 235 of the 240

Documented artifact:
available(i)   iff   i+3   emit a length-3 match to the MOST RECENT such p;  i += 3
available, bit 0  ->  emit the literal byte at i;                       i += 1
not available     ->  emit the literal byte at i (carries no bit);      i += 1

**Expected:** shows up as a shift in texture partway through.

### exploitation: Solve

solve.py is an independent, second bit-level DEFLATE implementation with its own bit reader, symbol decoder, and copy logic, built only from the public RFC 1951 fixed-Huffman tables — nothing here reuses the challenge's own encoder code. It verifies the PNG container end to end (chunk CRCs, header fields, the exact zlib framing, block type), decodes the channel rule itself (every match is length 3 to the most recent prior occurrence; every unavailable position emits an uncounted literal), then p

```bash
python3 solve.py
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/38-quietus.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/38-quietus.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
