# Writeup — Hex Vortex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04B95DA3A565F76E`
> Repository: ZeroDay-AGH/cyber-kampus-ctf-25-writeups
> Original path: hex_vortex/README.md
> Source: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/hex_vortex/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The program: 1. Keeps only hex digits (0–9, A–F) and dashes. 2. Removes dashes. 3. Requires exactly 20 hex characters → 10 bytes. So the serial is:

## Concept

The program: 1. Keeps only hex digits (0–9, A–F) and dashes. 2. Removes dashes. 3. Requires exactly 20 hex characters → 10 bytes. So the serial is:

## Objective

Reproduce the documented solution for Writeup — Hex Vortex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. **Input Parsing
- (2) XOR relationship between b1 and b2
- (2) XOR relationship between b1 and b2** (command 2)
- (3) Checksum of bytes 3–6

## Phases

### analysis: 1. **Input Parsing**

The program: 1. Keeps only hex digits (0–9, A–F) and dashes. 2. Removes dashes. 3. Requires exactly 20 hex characters → 10 bytes. So the serial is:

**Expected:** B0 B1 B2 B3 B4 B5 B6 B7 B8 B9

### analysis: **(2) XOR relationship between b1 and b2**

We are free to choose any byte for b1.

Documented artifact:
(b[1] ^ b[2]) == 0x5A

### analysis: **(2) XOR relationship between b1 and b2** (command 2)

We are free to choose any byte for b1.

Documented artifact:
b2 = b1 XOR 0x5A

### analysis: **(3) Checksum of bytes 3–6**

So byte 7 is the 8-bit sum of bytes 3–6.

Documented artifact:
sum3456 = (b[3] + b[4] + b[5] + b[6]) & 0xFF
b[7] == sum3456

### analysis: **(4) Checksum of bytes 0–7**

Thus bytes 8 and 9 store a 16-bit checksum of bytes 0–7:

Documented artifact:
sum0_7 = sum(b[:8]) & 0xFFFF
stored = (b[8] << 8) | b[9]
stored == sum0_7

### analysis: **(4) Checksum of bytes 0–7** (command 2)

Thus bytes 8 and 9 store a 16-bit checksum of bytes 0–7:

Documented artifact:
b[8] = high byte of sum
b[9] = low byte of sum

### analysis: 3. **Constructing a Valid Key**

To generate a valid key, you can freely choose: b1 b3, b4, b5, b6 Everything else is determined by checksums. The keygen provided in the challenge essentially does: Then it formats the 20 hex chars into groups of 5 (with dashes): This matches the structure expected by the validator.

Documented artifact:
b[0] = 0x7A
b[1] = random byte
b[2] = b[1] XOR 0x5A
b[3..6] = random bytes
b[7] = (b[3] + b[4] + b[5] + b[6]) mod 256
sum0_7 = sum(b[0..7]) mod 65536
b[8] = high byte of sum
b[9] = low byte of sum

**Expected:** ABCDE-FGHIJ-KLMNO-PQRST

### analysis: 4. **Example Valid Key**

Using the provided keygen, any generated key works. A sample output might look like: (Your specific key will differ because the generator picks random bytes.) Entering a valid key gives the flag. You can find the keygen in keygen.py.

**Expected:** 7A134-0C5EE-5A9D2-34F70

## Source

- Repository: `ZeroDay-AGH/cyber-kampus-ctf-25-writeups`
- Path: `hex_vortex/README.md`
- Commit: `a16b35c70c9fa1661f2997019b57770b3cbf17f8`
- URL: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/hex_vortex/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
