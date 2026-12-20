# Hybrid Ransomware Decryption: SecLeaf

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C6D2689F16AC6A2`
> Repository: anousheh-qureshi/secleaf-2026-writeups
> Original path: crypto/null-vector-ransomware.md
> Source: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/crypto/null-vector-ransomware.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Binary Header and Format Dissection 2. RSA Master Key Reconstruction and Session Key Recovery 3. Outer Layer Decryption (AES-256-CBC) 4. Cryptanalysis of the Post-Processing S-Box Layer 5. Full Document and Asset Key Recovery 6. Identified Decoys and Traps 7. Flag

## Concept

Inspecting unpadded.bin reveals a structural 512-byte framing: Block 0: bytes 0..511 (512 bytes) Block 1: bytes 512..596 (85 bytes) Comparing offsets reveals an exact 46-byte identical slice between the two blocks: Because metadata padding in these documents consists of null bytes (0x00), the cipher outputs the raw keystream K[i] directly. Mapping bytes into rotated space, Z[i] = ROTR8(K[i], 5), uncovers a strictly periodic difference sequence with period T = 20. This allows complete keystream reconstruction across all 512 bytes. Frequency analysis over Block 0 then yields the affine substitution:

## Objective

Reproduce the documented solution for Hybrid Ransomware Decryption: SecLeaf and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Binary Header and Format Dissection
- 2. RSA Master Key Reconstruction and Session Key Recovery
- 3. Outer Layer Decryption (AES-256-CBC)
- 4. Cryptanalysis of the Post-Processing S-Box Layer

## Tools

python, openssl

## Phases

### analysis: 1. Binary Header and Format Dissection

Inspecting the raw layout of classified_report.locked (886 bytes) reveals four distinct binary segments:

Documented artifact:
+-------------------+--------------------+--------------------+-----------------------+
|  Magic / Version  |  RSA Encrypted Key |    AES-CBC IV      |     AES Ciphertext    |
|     (6 bytes)     |    (256 bytes)     |     (16 bytes)     |      (608 bytes)      |
+-------------------+--------------------+--------------------+-----------------------+
0                   6                   262                  278                     886

### exploitation: 2. RSA Master Key Reconstruction and Session Key Recovery

Using the quantum factorization output (N = p * q, e = 0x10001), compute Euler's totient and the private exponent: Decryption unmasks 224 null bytes (the NullVector signature) followed by the 32-byte AES key:

```python
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
m_int = pow(int.from_bytes(rsa_block, 'big'), d, N)
decrypted_block = m_int.to_bytes(256, 'big')
```

**Expected:** AES-256 Key: 078440dd9f8c28d0a8e90f37efd987f736e67023762a2bfbe32cbac9d7afa8d7
AES-CBC IV:  570d8115917ada6efd6e9cf0f5a90025

### exploitation: 3. Outer Layer Decryption (AES-256-CBC)

Decrypting the 608 ciphertext bytes with AES-256-CBC and removing the 11-byte PKCS#7 padding yields unpadded.bin (exactly 597 bytes):

```bash
openssl enc -d -aes-256-cbc \
  -K 078440dd9f8c28d0a8e90f37efd987f736e67023762a2bfbe32cbac9d7afa8d7 \
  -iv 570d8115917ada6efd6e9cf0f5a90025 \
  -in ciphertext.bin -out unpadded.bin
```

### analysis: 4. Cryptanalysis of the Post-Processing S-Box Layer

Inspecting unpadded.bin reveals a structural 512-byte framing: Block 0: bytes 0..511 (512 bytes) Block 1: bytes 512..596 (85 bytes) Comparing offsets reveals an exact 46-byte identical slice between the two blocks: Because metadata padding in these documents consists of null bytes (0x00), the cipher outputs the raw keystream K[i] directly. Mapping bytes into rotated space, Z[i] = ROTR8(K[i], 5), uncovers a strictly periodic difference sequence with period T = 20. This allows complete keystream r

Documented artifact:
unpadded[38:84] == unpadded[550:596]    (offset difference = 512)

**Expected:** reveals a structural 512-byte framing: Block 0: bytes 0.

### analysis: 4. Cryptanalysis of the Post-Processing S-Box Layer (command 2)

Inspecting unpadded.bin reveals a structural 512-byte framing: Block 0: bytes 0..511 (512 bytes) Block 1: bytes 512..596 (85 bytes) Comparing offsets reveals an exact 46-byte identical slice between the two blocks: Because metadata padding in these documents consists of null bytes (0x00), the cipher outputs the raw keystream K[i] directly. Mapping bytes into rotated space, Z[i] = ROTR8(K[i], 5), uncovers a strictly periodic difference sequence with period T = 20. This allows complete keystream r

Documented artifact:
Plaintext[i] = ROTR8((C[i] ^ K[i]) ^ 0xa7, 5) & 0x7f

**Expected:** reveals a structural 512-byte framing: Block 0: bytes 0.

## Source

- Repository: `anousheh-qureshi/secleaf-2026-writeups`
- Path: `crypto/null-vector-ransomware.md`
- Commit: `8bdbec0f3c0b61d662dda69300d73599116a44f1`
- URL: https://github.com/anousheh-qureshi/secleaf-2026-writeups/blob/8bdbec0f3c0b61d662dda69300d73599116a44f1/crypto/null-vector-ransomware.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
