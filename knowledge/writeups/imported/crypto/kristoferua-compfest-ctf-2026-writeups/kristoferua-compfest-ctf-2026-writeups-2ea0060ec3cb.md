# Kuliah67 Archive

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97E7B4731BFB79AF`
> Repository: kristoferUA/COMPFEST-CTF-2026-writeups
> Original path: COMPFEST18-kuliah67-archive-writeup/README.md
> Source: https://github.com/kristoferUA/COMPFEST-CTF-2026-writeups/blob/6bc274fb4c306748a7500b39713e5304ea8d579e/COMPFEST18-kuliah67-archive-writeup/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The archive contains: chall.py defines the cipher and the sealing format. records.json describes plaintext sets, while records.bin stores the matching ciphertext blocks. sealed.json contains the encrypted final secret. The cipher uses 12-byte blocks: The key consists of 12 independent 20-bit words: The important split is: The round keys only depend on high: The final byte layer uses both parts, but in a separable way: So the attack can be split into two stages:

## Concept

The archive contains: chall.py defines the cipher and the sealing format. records.json describes plaintext sets, while records.bin stores the matching ciphertext blocks. sealed.json contains the encrypted final secret. The cipher uses 12-byte blocks: The key consists of 12 independent 20-bit words: The important split is: The round keys only depend on high: The final byte layer uses both parts, but in a separable way: So the attack can be split into two stages:

## Objective

Reproduce the documented solution for Kuliah67 Archive and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge files
- Challenge files (command 2)
- Challenge files (command 3)
- What the records give us

## Tools

python, file

## Phases

### analysis: Challenge files

The archive contains: chall.py defines the cipher and the sealing format. records.json describes plaintext sets, while records.bin stores the matching ciphertext blocks. sealed.json contains the encrypted final secret. The cipher uses 12-byte blocks: The key consists of 12 independent 20-bit words: The important split is: The round keys only depend on high: The final byte layer uses both parts, but in a separable way: So the attack can be split into two stages:

```python
N = 12
P = 96
```

**Expected:** chall.py
records.json
records.bin
sealed.json
...
key = [k0, k1, ..., k11]
0 <= ki < 2^20
...
1. Recover the 12 high parts with an integral property.
2. Recover the 12 low bytes with one known plaintext/ciphertext pair.

### analysis: Challenge files (command 2)

The archive contains: chall.py defines the cipher and the sealing format. records.json describes plaintext sets, while records.bin stores the matching ciphertext blocks. sealed.json contains the encrypted final secret. The cipher uses 12-byte blocks: The key consists of 12 independent 20-bit words: The important split is: The round keys only depend on high: The final byte layer uses both parts, but in a separable way: So the attack can be split into two stages:

```python
high[i] = key[i] >> 8
low[i]  = key[i] & 0xff
```

**Expected:** chall.py
records.json
records.bin
sealed.json
...
key = [k0, k1, ..., k11]
0 <= ki < 2^20
...
1. Recover the 12 high parts with an integral property.
2. Recover the 12 low bytes with one known plaintext/ciphertext pair.

### analysis: Challenge files (command 3)

The archive contains: chall.py defines the cipher and the sealing format. records.json describes plaintext sets, while records.bin stores the matching ciphertext blocks. sealed.json contains the encrypted final secret. The cipher uses 12-byte blocks: The key consists of 12 independent 20-bit words: The important split is: The round keys only depend on high: The final byte layer uses both parts, but in a separable way: So the attack can be split into two stages:

```python
def _round_material(key):
    return b''.join((x >> 8).to_bytes(2, 'little') for x in key)
```

**Expected:** chall.py
records.json
records.bin
sealed.json
...
key = [k0, k1, ..., k11]
0 <= ki < 2^20
...
1. Recover the 12 high parts with an integral property.
2. Recover the 12 low bytes with one known plaintext/ciphertext pair.

### analysis: What the records give us

records.json contains many affine plaintext sets. The useful ones have dimension d = 9 and count = 512: A block in one set is generated as: Since d = 9, each set contains all 2^9 points of a 9-dimensional affine space. That is the intended hint: use a higher-order integral attack.

Documented artifact:
{
  "d": 9,
  "base": "...",
  "basis": ["...", "...", "..."],
  "offset": 0,
  "count": 512
}

### analysis: What the records give us (command 2)

records.json contains many affine plaintext sets. The useful ones have dimension d = 9 and count = 512: A block in one set is generated as: Since d = 9, each set contains all 2^9 points of a 9-dimensional affine space. That is the intended hint: use a higher-order integral attack.

```python
pt = base
for bit in range(d):
    if mask >> bit & 1:
        pt ^= basis[bit]
```

### analysis: Why the integral works

Each normal round is: The nonlinear function _g contains only quadratic terms, for example: So one round at most doubles the algebraic degree. After three rounds the degree is at most: For a Boolean function with algebraic degree smaller than d, the xor of the function over a full d-dimensional affine space is zero. Here: Therefore, before the final byte layer, every state bit should xor to zero across each 512-block set.

```python
s = bytes(_g(a ^ b) for a, b in zip(s, k))
s = _permute(s)
```

**Expected:** 2^3 = 8
...
degree <= 8
d = 9

### analysis: Why the integral works (command 2)

Each normal round is: The nonlinear function _g contains only quadratic terms, for example: So one round at most doubles the algebraic degree. After three rounds the degree is at most: For a Boolean function with algebraic degree smaller than d, the xor of the function over a full d-dimensional affine space is zero. Here: Therefore, before the final byte layer, every state bit should xor to zero across each 512-block set.

```python
b[1] & b[2]
```

**Expected:** 2^3 = 8
...
degree <= 8
d = 9

### analysis: Removing the final byte layer

The final layer for byte i is: For a guessed high, we know M_high, so we can invert the linear part and then invert q: For the correct high, the xor over every d = 9 set becomes zero. Wrong high values fail quickly. The low byte does not have to be known during this stage. It is only a constant xor at the end of the byte layer, and the challenge construction keeps the integral distinguisher valid for the correct matrix index. For every byte position we brute-force only 4096 values: The recovered

```python
candidate_state_byte = qinv(M_high^-1(c))
```

**Expected:** c = M_high(q(x)) xor low
...
12 positions * 4096 high candidates

### analysis: Removing the final byte layer (command 2)

The final layer for byte i is: For a guessed high, we know M_high, so we can invert the linear part and then invert q: For the correct high, the xor over every d = 9 set becomes zero. Wrong high values fail quickly. The low byte does not have to be known during this stage. It is only a constant xor at the end of the byte layer, and the challenge construction keeps the integral distinguisher valid for the correct matrix index. For every byte position we brute-force only 4096 values: The recovered

```python
high = [
    814, 3054, 3073, 2478,
    1374, 3970, 3836, 1142,
    664, 3332, 2904, 3245,
]
```

**Expected:** c = M_high(q(x)) xor low
...
12 positions * 4096 high candidates

### exploitation: Recovering the low bytes

Once the high parts are known, set all low bytes to zero: Encrypt one known plaintext block with key0. The result differs from the real ciphertext only by the final xor bytes: So: The recovered low bytes were: Full key:

```python
key0 = [h << 8 for h in high]
```

**Expected:** ct_real = ct_with_zero_low xor low

### exploitation: Recovering the low bytes (command 2)

Once the high parts are known, set all low bytes to zero: Encrypt one known plaintext block with key0. The result differs from the real ciphertext only by the final xor bytes: So: The recovered low bytes were: Full key:

```python
low[i] = ct_real[i] ^ ct_with_zero_low[i]
```

**Expected:** ct_real = ct_with_zero_low xor low

### exploitation: Recovering the low bytes (command 3)

Once the high parts are known, set all low bytes to zero: Encrypt one known plaintext block with key0. The result differs from the real ciphertext only by the final xor bytes: So: The recovered low bytes were: Full key:

```python
low = [
    141, 80, 135, 64,
    221, 1, 10, 74,
    23, 102, 3, 237,
]
```

**Expected:** ct_real = ct_with_zero_low xor low

## Source

- Repository: `kristoferUA/COMPFEST-CTF-2026-writeups`
- Path: `COMPFEST18-kuliah67-archive-writeup/README.md`
- Commit: `6bc274fb4c306748a7500b39713e5304ea8d579e`
- URL: https://github.com/kristoferUA/COMPFEST-CTF-2026-writeups/blob/6bc274fb4c306748a7500b39713e5304ea8d579e/COMPFEST18-kuliah67-archive-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
