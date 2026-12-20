# 37-mordant

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CDAF0CC7B63FEBA5`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/37-mordant.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/37-mordant.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

mordant.png — 1,656,336 B. A 1400x1900 8-bit grayscale scan of a dye house ledger page, built by hand rather than through a normal PNG encoder — because the encoder's free choices *are* the channel, and no library is allowed to make them for you. 1,656,015 B of that is the PNG itself; the last 321 bytes are an appended ZIP, so the file opens correctly as both a PNG and a ZIP from the same path. mordant-notes.txt — the bath 5 working notes: the entire mechanism in a dyer's metaphor, including an explicit warning about the seventh share. description.txt — story only; "it was fixed six times" is the only mention of the number six outside the notes.

## Concept

mordant.png — 1,656,336 B. A 1400x1900 8-bit grayscale scan of a dye house ledger page, built by hand rather than through a normal PNG encoder — because the encoder's free choices *are* the channel, and no library is allowed to make them for you. 1,656,015 B of that is the PNG itself; the last 321 bytes are an appended ZIP, so the file opens correctly as both a PNG and a ZIP from the same path. mordant-notes.txt — the bath 5 working notes: the entire mechanism in a dyer's metaphor, including an explicit warning about the seventh share. description.txt — story only; "it was fixed six times" is the only mention of the number six outside the notes.

## Objective

Reproduce the documented solution for 37-mordant and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Outer lock: the scanline filter bytes
- Outer lock: the scanline filter bytes (command 2)
- Inner lock: the six shares
- The poisoned entry — the nastiest trap on the chain

## Tools

python, file

## Phases

### recon: Outer lock: the scanline filter bytes

Every PNG scanline is stored as one filter-type byte followed by the filtered row data. Which of the five standard filter types the encoder picks for a given row is a completely free choice — all five reconstruct the same pixels — and nothing downstream ever reports which one was used. Decoders discard it after unfiltering, bitplane tools only ever see the already-decoded image, file carvers work off signatures, and metadata tools read chunk headers. It's invisible in every direction the usual t

Documented artifact:
f=0  None   -> 0        f=3  Avg    -> 3
f=1  Sub    -> 1        f=4  Paeth  -> 0
f=2  Up     -> 2

**Expected:** output rather than a deliberately structured one.

### recon: Outer lock: the scanline filter bytes (command 2)

Every PNG scanline is stored as one filter-type byte followed by the filtered row data. Which of the five standard filter types the encoder picks for a given row is a completely free choice — all five reconstruct the same pixels — and nothing downstream ever reports which one was used. Decoders discard it after unfiltering, bitplane tools only ever see the already-decoded image, file carvers work off signatures, and metadata tools read chunk headers. It's invisible in every direction the usual t

Documented artifact:
inner = works_entry(flag37)                 # 57 bytes
lock2 = inner XOR stream(mordant_key)       # inner lock applied
lock1 = lock2 XOR stream(K(stage-36 flag))  # outer lock applied, written to the file

**Expected:** output rather than a deliberately structured one.

### analysis: Inner lock: the six shares

The second key is: — the eight bytes sitting after the 0x1F in every works entry since stage 31, that nothing in any of those six stages ever explicitly asked you to keep. If you discarded them, you have to go back and re-open all six. The notes state this plainly: There is ... eight octets that were not the seal and that nothing asked you to keep. ... You will have thrown them away. Most do. Go back and get them. Both locks bite independently: peeling only the outer lock (with the stage-36 keys

Documented artifact:
SHA-256(share_31 || share_32 || share_33 || share_34 || share_35 || share_36)
= 6a740af806883729614d6e8114eb2059f4555b33d1f29320be1a67aefa9c1208

### analysis: The poisoned entry — the nastiest trap on the chain

Reading bitplane 0, row-major, MSB-first, unkeyed, starting from pixel 0 — the very first place any generic tool looks, in the first order it tries — produces a complete, valid, CRC-correct works entry: Correct PL8 stamp, correct length, correct CRC-32. The container check — your only oracle for six straight stages on a chain with no verify binary — says yes. It's lying, on purpose, twice over: The flag text is stage 36's real flag with a single substitution: a lowercase l where an i belongs (Nu

Documented artifact:
<REDACTED_FLAG>  ||  0x1F  ||  c8b41d7e93502af6

**Expected:** returns nothing, with no indication of how close you were.

### exploitation: Solve

solve.py runs against the shipped bytes plus the stage-36 flag and all six mordant shares, using an independent PNG reader — it walks the chunk stream itself, verifies every chunk's CRC, inflates the IDAT stream, and unfilters all 1900 lines by hand (including Paeth prediction) rather than relying on an image library, cross-checking the result against PIL's own decode. It also finds and decodes the poisoned plain-LSB decoy, and dynamically detects the one-character homoglyph against the stage-36

```bash
python3 solve.py
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/37-mordant.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/37-mordant.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
