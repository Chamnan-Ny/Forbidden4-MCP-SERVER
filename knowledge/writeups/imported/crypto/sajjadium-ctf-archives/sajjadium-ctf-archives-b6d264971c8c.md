# anonymous)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1F667F7DAB3AE20`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/KBxAc/2026/crypto/The_Last_Protocol/notebook.pdf
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/KBxAc/2026/crypto/The_Last_Protocol/notebook.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Ctfs
**Difficulty:** 

## Description

The following pages were recovered from the calibration engineer's private notebook.

## Concept

The following pages were recovered from the calibration engineer's private notebook.

## Objective

Reproduce the documented solution for anonymous) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. BLOCK STRUCTURE
- 2. ROUND MATERIAL
- 3. ROUND FUNCTION
- 4. BYTE ORDER AND BLOCK PROCESSING

## Phases

### analysis: 1. BLOCK STRUCTURE

The archive transformation operates on 64-bit blocks. Each block is divided into two 32-bit halves. The transformation is a Feistel network. Its structure allows the transformation to be reversed when the round keys are known. Notation: The round relationship is: The archive uses eight rounds. The round keys are not stored alongside the ciphertext.

**Expected:** L_r = left half entering round r
R_r = right half entering round r
K_r = round key for round r
...
L_(r+1) = R_r
R_(r+1) = L_r XOR F(R_r, K_r, r)

### analysis: 2. ROUND MATERIAL

The transformation uses eight distinct 256-bit round keys. The round function consumes the first eight bytes of each key. A. The recovered history The ordered state history recovered from the transmission and fragments is the foundation of the cryptographic material. Preserve the correct order; a different ordering produces different derived values. B. Representation C. Root and chained material The protocol identifier and the serialized state history contribute to the initial cryptographic root

**Expected:** State values: decimal integers
State separator: colon (:)
Text encoding: UTF-8
Digest algorithm: SHA-256
...
k = int.from_bytes(K_r[:8], 'big')
key_low = k & 0xffffffff
key_high = (k >> 32) & 0xffffffff

### analysis: 3. ROUND FUNCTION

The function F accepts a 32-bit right word, a 32-byte round key, and a round number r. Intermediate arithmetic uses unsigned 32-bit words wherever a mask is specified. Constants Purpose Value 32-bit mask 0xffffffff Round constant 0x9E3779B9 Mixing constant 0x045D9F3B Exact operation sequence Rotation definition Rotate left by (3 * r) mod 32 bits. Reduce the rotation amount modulo 32 before applying the rotation. Shift and masking details In step 5, evaluate both shifted expressions using the val

**Expected:** MASK32 = 0xffffffff
1. k = int.from_bytes(K_r[:8], 'big')
...
2. x = (R_r XOR (k AND MASK32)
XOR ((k >> 32) AND MASK32)) AND MASK32
3. x = (x + r * 0x9E3779B9) AND MASK32
...
4. x = ROTL32(x, (3 * r) mod 32)
5. x = x XOR ((x >> 13)
OR ((x > 16)
...
8. F(R_r, K_r, r) = x AND MASK32
...
ROTL32(x, n) = ((x > (32 - n))) AND MASK32

### analysis: 4. BYTE ORDER AND BLOCK PROCESSING

All multi-byte values use network byte order (big-endian). For an eight-byte input block: Round processing After all eight rounds: Do not swap the halves after the final round. The output is the final left half followed by the final right half, both in big-endian byte order. The archive contains multiple blocks. Determine the original block boundaries and the padding convention from the supplied evidence before processing the archive.

**Expected:** left = int.from_bytes(block[0:4], 'big')
right = int.from_bytes(block[4:8], 'big')
...
for r = 1 through 8:
new_left = right
new_right = (left XOR F(right, K_r, r)) AND MASK32
left = new_left
right = new_right
...
output = left.to_bytes(4, 'big')
+ right.to_bytes(4, 'big')

### analysis: FA D9 24 EE CF 4A DE AF

Verification The test block is exactly eight bytes. Do not add padding to this block before testing it. If the result differs, check the recovered state order, key-schedule reconstruction, byte order, rotation direction, shift operations, and 32-bit masking.

**Expected:** "Verify the small block before processing the archive."

### analysis: 6. FINAL NOTE

The archive is not the final message. The engineer wrote:

**Expected:** "The first successful decryption only tells you that the machine has been rebuilt."
...
"What it says next is another problem."

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/KBxAc/2026/crypto/The_Last_Protocol/notebook.pdf`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/KBxAc/2026/crypto/The_Last_Protocol/notebook.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
