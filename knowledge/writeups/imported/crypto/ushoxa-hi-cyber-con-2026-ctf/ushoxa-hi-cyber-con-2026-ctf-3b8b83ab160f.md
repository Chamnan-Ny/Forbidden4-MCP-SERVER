# No Bit Sings Alone

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-567C90F5BDE339C0`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: steg/No Bit Sings Alone/No Bit Sings Alone.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/No%20Bit%20Sings%20Alone/No%20Bit%20Sings%20Alone.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

A tone-bitmap text block (artifacts/spectrogram_text_0-5s.png) reads: That gives the cipher, nonce and ciphertext, but not the key.

## Concept

A tone-bitmap text block (artifacts/spectrogram_text_0-5s.png) reads: That gives the cipher, nonce and ciphertext, but not the key.

## Objective

Reproduce the documented solution for No Bit Sings Alone and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Spectrogram text (both channels, ~0.7–5 s, 7–18 kHz)
- 3. Sample selection + parity (left channel)
- 4. Finite field + inverse NTT
- 5. Decrypt

## Tools

file

## Phases

### analysis: 1. Spectrogram text (both channels, ~0.7–5 s, 7–18 kHz)

A tone-bitmap text block (artifacts/spectrogram_text_0-5s.png) reads: That gives the cipher, nonce and ciphertext, but not the key.

Documented artifact:
AES256GCM
N=99CB9C49E4C83527CE6F89D9                 ← 12-byte GCM nonce
C0=8A845BA500DE25B749F1FF63CCFF
C1=9D2D9FD8D2614E19BCA42CC7E438
C2=B31407AE896311C3AADCF9327610
C3=478444A09EF6FE3650DF7EBEC3B7
C4=1FF18CF0EB728DBFA791B7485D76
C5=7172AE8493A8715210B5                     ← 80 bytes = 64-byte ciphertext + 16-byte tag

### analysis: 3. Sample selection + parity (left channel)

The hint says to use the bin as a step for choosing samples in the *other* channel, with positions wrapping around inside each block. For block b with step k, take the LSBs of the left-channel samples at Reading those bits directly gives noise. They are a Hamming(31,26) codeword, and the message is the syndrome: XOR the column index of every set bit. The block's frequency also shifts the parity layout, so bit j gets column (j − k) mod 31 + 1. Each block then yields a 5-bit syndrome, MSB first. 5

Documented artifact:
pos_j = b·4096 + ((j+1)·k mod 4096),   j = 0..30          (31 bits per block)

### analysis: 4. Finite field + inverse NTT

Group the bits into 32 nine-bit values. They are all ≤ 256, so they are elements of GF(257). They are an NTT of length 32 over GF(257). Applying the inverse NTT (root 136, then multiplying by 32⁻¹ mod 257) gives 32 values that are all < 256. That is the AES-256 key:

**Expected:** 8da8dca0aa79a8a2b1e1aef181e98e63fcca7da26d49d6dbffdb461e3ecd544d

### exploitation: 5. Decrypt

AES-256-GCM with the spectrogram nonce authenticates and decrypts:

Documented artifact:
00 32 | <REDACTED_FLAG> | padding
len=50

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `steg/No Bit Sings Alone/No Bit Sings Alone.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/No%20Bit%20Sings%20Alone/No%20Bit%20Sings%20Alone.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
