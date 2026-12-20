# Lossless, Not Harmless

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C3E3FA4093AB317`
> Repository: hax1ng/Cryovault-2026-Quals
> Original path: forensics/lossless-not-harmless/README.md
> Source: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/lossless-not-harmless/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

An archive server re-compresses every image that comes through it with its own in-house compressor. One picture that passed through is hiding a message. You are given one file, mosaic_0417.png. The flag is in isfcr{...} format.

## Concept

Reproduce the documented solution for Lossless, Not Harmless and recover the flag.

## Objective

Reproduce the documented solution for Lossless, Not Harmless and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Vulnerability / Core Concept
- Exploitation
- Flag

## Tools

python, file, exiftool, pngcheck

## Phases

### analysis: Initial Analysis

The visible picture is innocent — a valid 256×300 indexed-color PNG. The interesting part is *how its pixel data was compressed*. The usual checks surface two suspicious text fields: The Comment is Base64 and decodes to  — a deliberate decoy. The real clue is the Software field: dfl → DEFLATE, the compression used inside PNG IDAT chunks. equivalent-match mode → the compressor chooses between LZ77 matches that decompress to identical bytes. flush=sync → look at the padding

```bash
file mosaic_0417.png
pngcheck -vv mosaic_0417.png
exiftool mosaic_0417.png
```

**Expected:** Software : dfl-stitch 2.3 (equivalent-match mode, flush=sync)
Comment  : aXNmY3J7bm9wZV9ub3RfdGhpc19vbmV9

### analysis: Vulnerability / Core Concept

"Lossless" only means decompression recreates the original pixels. It does not mean there is a single valid compressed representation of those pixels. This compressor exploits two degrees of freedom invisible to any standard decoder: Channel 1 — equivalent-match parity. DEFLATE replaces repeats with LZ77 *length/distance* matches ("copy 12 bytes from 120 back"). Often the same bytes appear at several earlier distances, so the compressor can pick an even distance for 0, odd for 1. A match only ca

**Expected:** ks_i = SHA256(key | nonce | u32be(i));  ct = pt ^ ks;
tag  = HMAC-SHA256(key, nonce | ct)[:8];  blob = nonce8 | ct | tag8

### exploitation: Exploitation

1. Extract the DEFLATE stream by concatenating the IDAT chunks (extract_idat.py → stream.zlib). 2. Disassemble it with infgen to get both the token listing and the bit-level listing: infgen -q stream.zlib > tokens.txt # literal/match tokens infgen -ddq stream.zlib > bits.txt # detailed bit-level dump 3. Channel 1: replay the tokens to rebuild the output, and at every match search the 32 KiB window for equivalent distances. Keep only matches where both parities are reachable, and record the parit

**Expected:** $ python3 solve.py
INSTRUCTIONS: key: 128 pad bits discarded by decoder ...
KEY: 2814c69217b303ec00c6280fa2c50286
FLAG:

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- Lossless compression has representational slack: equivalent LZ77 matches and ignored alignment bits are classic steganographic carriers.
- infgen is the right tool for reading DEFLATE at the token and bit level.
- Watch bit endianness — DEFLATE packs bits LSB-first within a byte; infgen displays runs MSB-first.
- Metadata can lie (the Base64 decoy) *and* tell the truth (the Software string naming the exact technique).

## Source

- Repository: `hax1ng/Cryovault-2026-Quals`
- Path: `forensics/lossless-not-harmless/README.md`
- Commit: `f93878a9e631c8fa68c5a49d1e1add381aec4b5b`
- URL: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/lossless-not-harmless/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
