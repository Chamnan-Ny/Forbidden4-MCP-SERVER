# CTF Crypto - PRNG & Key Recovery - Blum-Blum-Shub (BBS) — LSB Hardness & Parity Trap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B5C7BE3B12559DB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#blum-blum-shub-bbs-lsb-hardness-parity-trap
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

BBS: x_{i+1} = x_i^2 mod n where n = p*q, p,q primes = 3 mod 4. Security relies on quadratic residuosity — predicting the LSB is as hard as factoring n — but CTF breaks come from n even, small n, or repeated same-bit leakage that pins x_0 near a boundary.

## Concept

Apply the documented Blum-Blum-Shub (BBS) — LSB Hardness & Parity Trap technique when a challenge shows the same pattern.

## Objective

Apply the documented Blum-Blum-Shub (BBS) — LSB Hardness & Parity Trap technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- BBS: x_{i+1} = x_i^2 mod n where n = p*q, p,q primes = 3 mod 4. Security relies on quadratic residuosity — predicting the LSB is as hard as factoring n — but CTF breaks come from n
- Blum-Blum-Shub (BBS) — LSB Hardness & Parity Trap

## Tools

python, sage

## Phases

### analysis: Recognize Blum-Blum-Shub (BBS) — LSB Hardness & Parity Trap

BBS: x_{i+1} = x_i^2 mod n where n = p*q, p,q primes = 3 mod 4. Security relies on quadratic residuosity — predicting the LSB is as hard as factoring n — but CTF breaks come from n even, small n, or repeated same-bit leakage that pins x_0 near a boundary.

### exploitation: Blum-Blum-Shub (BBS) — LSB Hardness & Parity Trap

Apply the documented blum-blum-shub (bbs) — lsb hardness & parity trap technique with challenge-specific parameters and inspect the result.

```python
def bbs_next(x, n):
    return pow(x, 2, n)

def bbs_bits(x0, n, count):
    x = x0
    out = []
    for _ in range(count):
        x = pow(x, 2, n)
        out.append(x & 1)  # LSB oracle; some CTFs use parity (x % 2) or x & 1
    return out

# BBS is unbiased: P(LSB=0) ~ 0.5 when p,q = 3 mod 4 (Blum primes)
# When n is even, parity leaks directly and LSB is trivially predictable!
```

### analysis: Blum-Blum-Shub (BBS) — LSB Hardness & Parity Trap (implementation 2)

Apply the documented blum-blum-shub (bbs) — lsb hardness & parity trap technique with challenge-specific parameters and inspect the result.

```python
import hashlib

def bloom_parity_trap(n, bits):
    """If n even and 256 consecutive BBS bits are identical, we brute-force x0."""
    if n % 2 == 1:
        return None  # not trapped; need factoring path
    # All bits same => x0 had that parity throughout
    if len(set(bits)) != 1:
        return None
    const_bit = bits[0]
    # sha256('0'*256) vs sha256('1'*256) fingerprint — challenge checks this
    # HTB Bloom: service hashes the bitstring; we compare
    h0 = hashlib.sha256(b'0'*256).hexdigest()
    h1 = hashlib.sha256(b'1'*256).hexdigest()
    # Only 2 candidates survive: x0 even vs odd preimage
    # Brute-force x0 parity class and step backward via modular sqrt mod even n
    candidates = []
    if const_bit == 0:
        # x0 even — any even seed squares to even mod even n
        candidates = [2, 4]  # minimal even representatives; real solver tries sqrt chain
    else:
        candidates = [1, 3]
    return candidates, (h0, h1)

# Full BBS solver for even-n parity trap (HTB Bloom pattern)
def solve_bloom_bbs(n, observed_bits):
    # observed_bits is 256 copies of same bit? Then:
    assert len(observed_bits) == 256 and len(set(observed_bits)) == 1
    # Challenge expects you to notice the trap and return the 2 possible hash preimages
    bit = str(observed_bits[0])
    h = hashlib.sha256((bit*256).encode()).hexdigest()
    # The flag is hidden behind which candidate the oracle accepts
    print(h)
    # Then invert BBS one step at a time via Tonelli-Shanks mod n (when n even, just parity)
    return h
```

### analysis: Blum-Blum-Shub (BBS) — LSB Hardness & Parity Trap (implementation 3)

Apply the documented blum-blum-shub (bbs) — lsb hardness & parity trap technique with challenge-specific parameters and inspect the result.

```python
from sage.all import *

def sage_bbs_sqrt(x_next, n):
    # Square roots mod n = p*q via CRT; needs factorization
    # For even n, factor 2 out and solve mod odd part, then combine
    p, q = factor(n)  # Sage factor
    # Tonelli-Shanks for p,q = 3 mod 4: sqrt(x) = x^((p+1)//4) mod p
    roots_p = [pow(int(x_next % p), (int(p)+1)//4, int(p))]
    roots_p.append(int(p) - roots_p[0])
    roots_q = [pow(int(x_next % q), (int(q)+1)//4, int(q))]
    roots_q.append(int(q) - roots_q[0])
    # CRT combine — 4 roots
    return crt_combine(roots_p, roots_q, p, q)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#blum-blum-shub-bbs-lsb-hardness-parity-trap

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
