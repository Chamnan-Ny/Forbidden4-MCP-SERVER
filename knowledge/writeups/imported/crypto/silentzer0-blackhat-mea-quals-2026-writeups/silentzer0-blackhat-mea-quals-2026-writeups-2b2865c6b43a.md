# reduce-reuse-recycle — BlackHat MEA Quals 2026 (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDB3AF1AB93F860E`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: crypto/reduce-reuse-recycle/README.md
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/crypto/reduce-reuse-recycle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Two rounds. In each round you send a line, and for at most 6 characters of it the service encrypts a message under AES-GCM and prints *half* of the tag. Then you must produce the exact hex of a secret: A wrong answer raises AssertionError and the process dies. Everything must happen inside a single connection, under a 300-second alarm. The title spells out the whole attack: reduce (the tag is cut in half), reuse (key and nonce are reused for every encryption), recycle (round 2 hands you the halves you didn't get in round 1).

## Concept

Two rounds. In each round you send a line, and for at most 6 characters of it the service encrypts a message under AES-GCM and prints *half* of the tag. Then you must produce the exact hex of a secret: A wrong answer raises AssertionError and the process dies. Everything must happen inside a single connection, under a 300-second alarm. The title spells out the whole attack: reduce (the tag is cut in half), reuse (key and nonce are reused for every encryption), recycle (round 2 hands you the halves you didn't get in round 1).

## Objective

Reproduce the documented solution for reduce-reuse-recycle — BlackHat MEA Quals 2026 (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The challenge
- What is actually encrypted
- 2. Background: what a GCM tag actually is
- 2. Background: what a GCM tag actually is (command 2)

## Tools

python, file, pycryptodome, z3

## Phases

### analysis: 1. The challenge

Two rounds. In each round you send a line, and for at most 6 characters of it the service encrypts a message under AES-GCM and prints *half* of the tag. Then you must produce the exact hex of a secret: A wrong answer raises AssertionError and the process dies. Everything must happen inside a single connection, under a 300-second alarm. The title spells out the whole attack: reduce (the tag is cut in half), reuse (key and nonce are reused for every encryption), recycle (round 2 hands you the halv

```python
from Crypto.Cipher import AES
import os
import signal

signal.alarm(300)
keys = [os.urandom(16), os.urandom(16)]
for r in [0, 1]:
    for ch in input("> ")[:6]:
        cipher = AES.new(keys[0], AES.MODE_GCM, nonce=keys[1])
        cipher.encrypt(f"{ch}|encrypted by {keys[0].hex()}".encode())
        print(cipher.hexdigest()[r::2])
    assert input(f"keys[{r}]> ") == keys[r].hex()
print(os.environ.get("DYN_FLAG", "<REDACTED_FLAG>"))
```

### analysis: What is actually encrypted

"|encrypted by " is 14 characters and keys[0].hex() is 32, so the plaintext contains the answer to round 0. With a 1-byte ch the plaintext is 47 bytes.

Documented artifact:
f"{ch}|encrypted by {keys[0].hex()}"

### analysis: 2. Background: what a GCM tag actually is

For key K, let H = AES_K(0^128) be the GHASH subkey. With no AAD and ciphertext blocks C_1..C_n (the last one zero-padded), the tag is with all products in GF(2^128) (GHASH's bit-reflected field, poly x^128+x^7+x^2+x+1), L = len(AAD)‖len(C) in bits, and E(J0) = AES_K(J0). The nonce here is 16 bytes, not 12, so J0 is itself a GHASH: and the keystream is KS_i = AES_K(inc32^i(J0)), C_i = P_i ⊕ KS_i. I verified this model byte-for-byte against PyCryptodome before building anything on it:

Documented artifact:
T = C_1·H^(n+1) ⊕ C_2·H^n ⊕ … ⊕ C_n·H^2 ⊕ L·H ⊕ E(J0)

### analysis: 2. Background: what a GCM tag actually is (command 2)

For key K, let H = AES_K(0^128) be the GHASH subkey. With no AAD and ciphertext blocks C_1..C_n (the last one zero-padded), the tag is with all products in GF(2^128) (GHASH's bit-reflected field, poly x^128+x^7+x^2+x+1), L = len(AAD)‖len(C) in bits, and E(J0) = AES_K(J0). The nonce here is 16 bytes, not 12, so J0 is itself a GHASH: and the keystream is KS_i = AES_K(inc32^i(J0)), C_i = P_i ⊕ KS_i. I verified this model byte-for-byte against PyCryptodome before building anything on it:

Documented artifact:
J0 = IV·H^2 ⊕ len_block·H          (len_block = 128, i.e. 0x00…0080)

### analysis: 2. Background: what a GCM tag actually is (command 3)

For key K, let H = AES_K(0^128) be the GHASH subkey. With no AAD and ciphertext blocks C_1..C_n (the last one zero-padded), the tag is with all products in GF(2^128) (GHASH's bit-reflected field, poly x^128+x^7+x^2+x+1), L = len(AAD)‖len(C) in bits, and E(J0) = AES_K(J0). The nonce here is 16 bytes, not 12, so J0 is itself a GHASH: and the keystream is KS_i = AES_K(inc32^i(J0)), C_i = P_i ⊕ KS_i. I verified this model byte-for-byte against PyCryptodome before building anything on it:

Documented artifact:
47 dced46fa8a32e61cf467ed485a97e5a0 dced46fa8a32e61cf467ed485a97e5a0 True
48 bf912be32372f87a49f7d22d5cfd42fd bf912be32372f87a49f7d22d5cfd42fd True
49 d0f4ead9ada5aee7ca91493e1ed733e8 d0f4ead9ada5aee7ca91493e1ed733e8 True
50 7738b78d5b00d33c7a7f8a0555a7f8c2 7738b78d5b00d33c7a7f8a0555a7f8c2 True

### analysis: The consequence

Key and nonce never change, so H, E(J0) and every KS_i are constants. Substituting C_i = P_i ⊕ KS_i: The tag is an affine function of the plaintext, and the plaintext contains the key. That is the whole vulnerability. Multiplication by a fixed field element is GF(2)-linear, so every tag bit is an XOR of plaintext bits plus an unknown constant — and XOR survives the nibble truncation: if I observe bit *p* of two tags, I observe bit *p* of their difference.

Documented artifact:
T = [ Σ P_i·H^(n+1-i) ] ⊕ [ Σ KS_i·H^(n+1-i) ⊕ L·H ⊕ E(J0) ]
     \__ known-linear in plaintext __/   \____ unknown constant, per block count ____/

### exploitation: 4. Step 1 — recovering `H`

Two queries with the same layout differ only in block 1, so Writing X = H^4 and noting that "multiply by δ" is a 128×128 GF(2) matrix M_δ, each observed tag bit gives one linear equation in X. One pair yields 64 equations; I need 128, so two pairs. This is where a naive character choice fails. My first attempt ('a'/'b' and two arbitrary 2-byte characters) gave rank 92, i.e. 2³⁶ candidates for X. The reason is structural: let π be the projection onto the leaked bits and K = ker π (dim 64, the "lo

Documented artifact:
T_a ⊕ T_b = δ·H^4          δ = (known plaintext difference in block 1)

### exploitation: 4. Step 1 — recovering `H` (command 2)

Two queries with the same layout differ only in block 1, so Writing X = H^4 and noting that "multiply by δ" is a 128×128 GF(2) matrix M_δ, each observed tag bit gives one linear equation in X. One pair yields 64 equations; I need 128, so two pairs. This is where a naive character choice fails. My first attempt ('a'/'b' and two arbitrary 2-byte characters) gave rank 92, i.e. 2³⁶ candidates for X. The reason is structural: let π be the projection onto the leaked bits and K = ker π (dim 64, the "lo

Documented artifact:
δ1^-1·K  ∩  δ2^-1·K = {0}    ⟺    K ∩ cK = {0},   c = δ1·δ2^-1

### exploitation: 4. Step 1 — recovering `H` (command 3)

Two queries with the same layout differ only in block 1, so Writing X = H^4 and noting that "multiply by δ" is a 128×128 GF(2) matrix M_δ, each observed tag bit gives one linear equation in X. One pair yields 64 equations; I need 128, so two pairs. This is where a naive character choice fails. My first attempt ('a'/'b' and two arbitrary 2-byte characters) gave rank 92, i.e. 2³⁶ candidates for X. The reason is structural: let π be the projection onto the leaked bits and K = ker π (dim 64, the "lo

Documented artifact:
dim 18  δ1=0x12…  δ2=0x1208…
dim 0   δ1=0x21…  δ2=0x033f…      ← full rank

### analysis: 5. Step 2 — turning the leak into linear equations on the key

With H known, both cross-layout pairs — (47, 48) and (49, 50) — give equations whose only unknowns are the key-hex bytes: 64 observed bits per pair → 128 equations.

Documented artifact:
ΔT = Δ(known bytes) ⊕ Σ_j Σ_b h_j[b]·(coeff difference)   ⊕ ΔL·H

### exploitation: Exploiting the hex alphabet

A hex character byte is one of 0x30–0x39 or 0x61–0x66. Looking at the bits: so for every hex byte: b7 = 0 and b5 = 1 — constants, they move to the right-hand side; b6 = L ("is a letter") and b4 = ¬L — one variable, not two. Each of the 32 hex characters therefore has only 5 unknown bits (L, m0..m3) of which only 16 of 32 patterns are legal (L=0 → m ≤ 9, L=1 → 1 ≤ m ≤ 6) — exactly the 4 bits of real entropy per character, 128 bits total. This substitution shrinks the search space by 2⁹⁶ before an

Documented artifact:
'0'–'9' = 0011 dddd        'a'–'f' = 0110 mmmm

### exploitation: 6. Step 3 — closing the 16-bit gap with information-set decoding

The way out is a bias in the hex alphabet. Consider bit 3 of the low nibble (value 8): it is set only for '8' and '9', i.e. for 2 of the 16 legal patterns: So: pick a random subset T of 24 hex positions and *guess* that none of them is '8' or '9'. That adds 24 linear equations, collapsing the solution space from dimension 48 to 24 — small enough to enumerate exhaustively — and the guess is right with probability Each iteration: 1. add the 24 guessed equations to the 128 real ones (variables: 160

Documented artifact:
P(nibble bit 3 = 0) = 14/16 = 7/8

**Expected:** (7/8)^24 ≈ 4.06 %   →  ~25 iterations expected
...
elim 0.013s/it   groups 0.000s/it   enum 0.186s/it
leaves med 4.92e+06  max 9.83e+06

## Failed Approaches / Negative Results

- z3 over the raw byte variables — 128 dense XOR constraints over 256 bit-variables: no
- CryptoMiniSat with native XOR — finds *a* solution in 2.5 s (Gauss elimination inside the
- Brute-forcing the 2¹⁶ keystream bytes and solving each 32-dimensional residual system —
- Enumerating the full 48-dimensional solution space — DFS node count peaks at ≈2³⁸.

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `crypto/reduce-reuse-recycle/README.md`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/crypto/reduce-reuse-recycle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
