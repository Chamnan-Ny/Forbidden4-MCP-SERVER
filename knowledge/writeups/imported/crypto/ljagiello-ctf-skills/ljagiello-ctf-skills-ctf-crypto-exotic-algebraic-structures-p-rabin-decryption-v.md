# CTF Crypto - Exotic Algebraic Structures (Part 2) - Rabin Decryption via Four-Roots CRT Combination (Pragyan CTF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77DD38AA942DF218`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#rabin-decryption-via-four-roots-crt-combination-pragyan-ctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Help Rabin): Rabin encrypts c = m^2 mod n with n = p*q and p, q ≡ 3 mod 4. Once p, q are recovered (here by Fermat-style square-root search because q = nextPrime(p+1) sits right next to p), compute mp = c^((p+1)/4) mod p and mq = c^((q+1)/4) mod q, then combine via extended GCD to yield four square roots ±r, ±s. Only one of the four decodes to readable text — that's the plaintext.

## Concept

Apply the documented Rabin Decryption via Four-Roots CRT Combination (Pragyan CTF 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Rabin Decryption via Four-Roots CRT Combination (Pragyan CTF 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Help Rabin): Rabin encrypts c = m^2 mod n with n = p*q and p, q ≡ 3 mod 4. Once p, q are recovered (here by Fermat-style square-root search because q = nextPrime(p+1) sits right n
- Rabin Decryption via Four-Roots CRT Combination (Pragyan CTF 2019)

## Tools

python, radare2, pycryptodome

## Phases

### analysis: Recognize Rabin Decryption via Four-Roots CRT Combination (Pragyan CTF 2019)

(Help Rabin): Rabin encrypts c = m^2 mod n with n = p*q and p, q ≡ 3 mod 4. Once p, q are recovered (here by Fermat-style square-root search because q = nextPrime(p+1) sits right next to p), compute mp = c^((p+1)/4) mod p and mq = c^((q+1)/4) mod q, then combine via extended GCD to yield four square roots ±r, ±s. Only one of the four decodes to readable text — that's the plaintext.

### exploitation: Rabin Decryption via Four-Roots CRT Combination (Pragyan CTF 2019)

Apply the documented rabin decryption via four-roots crt combination (pragyan ctf 2019) technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Util.number import inverse

def ext_gcd(a, b):
    c0, c1, a0, a1, b0, b1 = a, b, 1, 0, 0, 1
    while c1:
        q, r = divmod(c0, c1)
        c0, c1 = c1, r
        a0, a1 = a1, a0 - q * a1
        b0, b1 = b1, b0 - q * b1
    return a0, b0, c0

# p, q already recovered (e.g. via Fermat: p ~ sqrt(n))
pe, qe = (p + 1) // 4, (q + 1) // 4
mp, mq = pow(c, pe, p), pow(c, qe, q)
yp, yq, _ = ext_gcd(p, q)                      # yp*p + yq*q == 1

r1 = (yp * p * mq + yq * q * mp) % n
r2 = n - r1
s1 = (yp * p * mq - yq * q * mp) % n
s2 = n - s1

for cand in (r1, r2, s1, s2):
    try:
        pt = bytes.fromhex(hex(cand)[2:])
        if pt.isascii(): print(pt)            # pick the readable one
    except Exception: pass
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#rabin-decryption-via-four-roots-crt-combination-pragyan-ctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
