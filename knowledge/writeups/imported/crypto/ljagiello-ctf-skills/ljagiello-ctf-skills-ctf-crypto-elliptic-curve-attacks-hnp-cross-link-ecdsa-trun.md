# CTF Crypto - Elliptic Curve Attacks - HNP Cross-Link: ECDSA Truncated Nonces → Lattice (8-sig example)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-755CFF8A109C4769`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/ecc-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#hnp-cross-link-ecdsa-truncated-nonces-lattice-8-sig-example
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Cross-link: Full HNP lattice construction lives in lattice-and-lwe.md:144 -- this box gives the minimal ECC wiring.

## Concept

Apply the documented HNP Cross-Link: ECDSA Truncated Nonces → Lattice (8-sig example) technique when a challenge shows the same pattern.

## Objective

Apply the documented HNP Cross-Link: ECDSA Truncated Nonces → Lattice (8-sig example) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Cross-link: Full HNP lattice construction lives in lattice-and-lwe.md:144 -- this box gives the minimal ECC wiring.
- HNP Cross-Link: ECDSA Truncated Nonces → Lattice (8-sig example)

## Tools

python, pycryptodome, sage, fpylll

## Phases

### analysis: Recognize HNP Cross-Link: ECDSA Truncated Nonces → Lattice (8-sig example)

Cross-link: Full HNP lattice construction lives in lattice-and-lwe.md:144 -- this box gives the minimal ECC wiring.

### exploitation: HNP Cross-Link: ECDSA Truncated Nonces → Lattice (8-sig example)

Apply the documented hnp cross-link: ecdsa truncated nonces → lattice (8-sig example) technique with challenge-specific parameters and inspect the result.

```python
from fpylll import IntegerMatrix, LLL
from Crypto.Util.number import inverse

# 8-sig truncated-nonce example: k_i = leaked_i*2^t + delta_i, delta_i in [0, 2^t)
# ECDSA: s_i*k_i - h_i == r_i*d (mod q)  =>  r_i*d - s_i*delta_i == s_i*leaked_i*2^t - h_i (mod q)
def build_hnp_8sig_lattice(q, rs, ss, hs, leaked, t):
    n = len(rs)  # n=8 typical
    assert n == 8
    rows = [[0]*(n+2) for _ in range(n+2)]
    for i in range(n):
        rows[i][i] = int(q)
    for i in range(n):
        rows[n][i] = int(ss[i] % q)
        rows[n+1][i] = int((hs[i] - ss[i]*leaked[i]*(1= (1= (1= (1<<t):
                                good = False
                                break
                        if good:
                            return d_try
    return None

# After LLL, if candidate is off by 1-2 bits, brute-force last 2 bits:
# for tweak in range(4): test d ^ tweak or d +/- tweak
```

### analysis: HNP Cross-Link: ECDSA Truncated Nonces → Lattice (8-sig example) (implementation 2)

Apply the documented hnp cross-link: ecdsa truncated nonces → lattice (8-sig example) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import Matrix, ZZ

def build_hnp_8sig_lattice_sage(q, rs, ss, hs, leaked, t):
    n = len(rs)
    M = Matrix(ZZ, n+2, n+2)
    for i in range(n):
        M[i,i] = q
    for i in range(n):
        M[n,i] = ss[i] % q
        M[n+1,i] = (hs[i] - ss[i]*leaked[i]*(1<<t)) % q
    M[n,n] = 1
    M[n+1,n+1] = q // (1<<t)
    return M.LLL()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/ecc-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/ecc-attacks.md#hnp-cross-link-ecdsa-truncated-nonces-lattice-8-sig-example

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
