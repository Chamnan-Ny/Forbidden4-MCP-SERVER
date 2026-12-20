# CTF Crypto - Modern Cipher Attacks (Part 4) - Sponge Construction Generality — SHA-3 / Keccak / Ascon / Gimli / Sparkle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF2862A961A62A64`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-4.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-4.md#sponge-construction-generality-sha-3-keccak-ascon-gimli-sparkle
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** CTF Skills
**Difficulty:** 

## Description

, Sparkle ARX 0x9e3779b9. 2. Handle endianness: read spec — Keccak/Gimli are LE lanes/words, Ascon/Esch are BE words. Swapping silently breaks tests. 3. Apply correct suffix/pad (0x06 vs 0x01 is the #1 interop bug). 4. Absorb $r$-bit blocks, permute $f$ each block, squeeze $output$ bits.

## Concept

Apply the documented Sponge Construction Generality — SHA-3 / Keccak / Ascon / Gimli / Sparkle technique when a challenge shows the same pattern.

## Objective

Apply the documented Sponge Construction Generality — SHA-3 / Keccak / Ascon / Gimli / Sparkle technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- , Sparkle ARX 0x9e3779b9. 2. Handle endianness: read spec — Keccak/Gimli are LE lanes/words, Ascon/Esch are BE words. Swapping silently breaks tests. 3. Apply correct suffix/pad (0
- Sponge Construction Generality — SHA-3 / Keccak / Ascon / Gimli / Sparkle

## Tools

python, pycryptodome, sage, sympy

## Phases

### analysis: Recognize Sponge Construction Generality — SHA-3 / Keccak / Ascon / Gimli / Sparkle

, Sparkle ARX 0x9e3779b9. 2. Handle endianness: read spec — Keccak/Gimli are LE lanes/words, Ascon/Esch are BE words. Swapping silently breaks tests. 3. Apply correct suffix/pad (0x06 vs 0x01 is the #1 interop bug). 4. Absorb $r$-bit blocks, permute $f$ each block, squeeze $output$ bits.

### exploitation: Sponge Construction Generality — SHA-3 / Keccak / Ascon / Gimli / Sparkle

Apply the documented sponge construction generality — sha-3 / keccak / ascon / gimli / sparkle technique with challenge-specific parameters and inspect the result.

```python
# Sponge generality — FIPS SHA3 vs Keccak, Ascon/Gimli endianness workflow
# pip install pycryptodome sha3  (hashlib primary, galois/sympy unnecessary here)
import hashlib

def sha3_vs_keccak(msg: bytes):
    # Primary: hashlib (FIPS SHA3) + pysha3 / pycryptodome Keccak (raw)
    fips = hashlib.sha3_256(msg).hexdigest()
    try:
        from Crypto.Hash import keccak
        raw = keccak.new(digest_bits=256)
        raw.update(msg)
        keccak_hex = raw.hexdigest()
    except ImportError:
        import sha3  # pysha3
        keccak_hex = sha3.keccak_256(msg).hexdigest()
    return fips, keccak_hex

# Endianness workflow for offline sponge reimplementation
def le_lane(x: int) -> bytes:
    return x.to_bytes(8, 'little')

def be_lane(x: int) -> bytes:
    return x.to_bytes(8, 'big')

# Keccak state is 5x5 lanes LE; Ascon is 5 x 64-bit BE words; Gimli is 3x128 LE columns
# When reimplementing, match challenge's lane order:
#  - Keccak/SHA3: lanes are x + 5*y indexed LE
#  - Ascon: state words x0..x4 as BE uint64 (cipher spec)
#  - Gimli: columns as LE uint32 triples
# Example: absorb one block
fips, raw = sha3_vs_keccak(b"abc")
assert fips != raw  # 0x06 vs 0x01 matters
print(f"SHA3-256('abc')={fips}")
print(f"Keccak-256('abc')={raw}")
```

### analysis: Sponge Construction Generality — SHA-3 / Keccak / Ascon / Gimli / Sparkle (implementation 2)

Apply the documented sponge construction generality — sha-3 / keccak / ascon / gimli / sparkle technique with challenge-specific parameters and inspect the result.

```python
# Manual Keccak pad10*1 illustration (no library)
def pad101(rate_bytes: int, msg_len: int, suffix: int) -> bytes:
    # FIPS suffix 0x06, Keccak 0x01, Ascon 0x80, Sparkle 0x1F
    pad = bytearray()
    pad.append(suffix)
    # ... zero bytes ...
    # final byte OR 0x80
    return bytes(pad)

# Sage not needed; for matrix reasoning about sponge linear layer use sympy GF(2) as in modern-ciphers.md
from sympy import Matrix
M = Matrix([[1,1,0],[0,1,1],[1,0,1]])  # toy diffusion matrix
print(M.rref(iszerofunc=lambda x: x%2==0))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-4.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-4.md#sponge-construction-generality-sha-3-keccak-ascon-gimli-sparkle

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
