# Loose Lips

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F0841E76564FC88`
> Repository: hax1ng/H7CTF-2026-Quals
> Original path: crypto/loose-lips/README.md
> Source: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/crypto/loose-lips/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** H 7 CTF 2026 Quals
**Difficulty:** 

## Description

DecryptoStat crunches the numbers without ever peeking at your data, or so the pitch deck promises. The original service still hums along beside the hardened rewrite that was meant to make it behave. Both of them are hopeless at keeping a secret. (Sub: "Two versions, two keys neither was ever meant to let slip.")* Author: abu

## Concept

Reproduce the documented solution for Loose Lips and recover the flag.

## Objective

Reproduce the documented solution for Loose Lips and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Initial Analysis
- v2 — noise flooding is a red herring
- Exploitation
- Exploitation (command 2)

## Tools

python, file

## Phases

### analysis: Initial Analysis

The handout is ckks.py, a minimal CKKS scheme. The important parameters: The service exposes, per version vX: POST /vX/encrypt {values} → ciphertext (b, a) + an id POST /vX/decrypt {id} → the decoded slot vector POST /vX/recover {s} → the flag, if s is the right secret key The top-of-file comment is the whole tell: *"the flaw is not in this code; it is that the service returns the approximate (noisy) decryption."* decrypt literally computes d = b + a·s and returns decode(d) = m + e. That breaks

```python
N = 8
Q = (1 << 40) - 87     # prime modulus
DELTA = 1 << 25        # scale
# ternary secret s (coeffs in {-1,0,1}); encryption noise e = small(3) (coeffs in [-3,3])
# b = -a*s + m + e      (a is uniform random in R_q)
```

**Expected:** returns the approximate (noisy) decryption.

### analysis: v2 — noise flooding is a red herring

The "hardened" rewrite adds smudge noise to the *decrypt output* so the linear recovery is swamped. But flooding only corrupts what decrypt returns — the encryption relation is untouched: The secret is ternary of length 8, i.e. only 3^8 = 6561 possibilities. For each candidate s, compute center((b + a·s − m) mod Q) and keep it only if every coefficient lands in [-3, 3]. Checking two ciphertexts pins down a unique s — and we never touch the decrypt oracle at all. Recovered: s = [1, 0, 1, 1, -1, -

Documented artifact:
b + a·s = m + e,   with |e| ≤ 3 and m chosen by us (so m is known).

**Expected:** output* so the linear recovery is swamped.

### exploitation: Exploitation

The committed solve.py runs the linear recovery (see negacyclic_matrix, solve_mod), posts to encrypt/decrypt, encodes the slots back to the integer polynomial, and submits s to /recover: The cleaner, oracle-free v2 approach (the one that actually lands reliably) is the 3^8 brute force over the captured samples — using ckks.ring_mul/ring_sub and the |e| ≤ 3 bound: The captured ciphertexts used for this are in v1_sample.json / v1_decrypt.json and v2_sample.json / v2_decrypt.json (each _sample is a

```python
def recover(version, navg=1):
    ev = post(f"/{version}/encrypt", {"values": [0.0, 0.0, 0.0, 0.0]})
    b, a, cid = ev["b"], ev["a"], ev["id"]
    # (v2) averaging many noisy decrypts to cancel flooding — superseded by the brute force below
    acc = np.zeros(N // 2, dtype=complex)
    for _ in range(navg):
        d = post(f"/{version}/decrypt", {"id": cid})
        acc += np.array(slots_to_complex(d["result"]))
    slots = list(acc / navg)
    dpoly = encode(slots)                        # = b + a*s (mod Q)
    t = [(dpoly[k] - b[k]) % Q for k in range(N)]  # = a*s
    s = [to_ternary(x) for x in solve_mod(negacyclic_matrix(a), t, Q)]
    assert ckks.ring_mul(a, s) == t
    return s
```

### exploitation: Exploitation (command 2)

The committed solve.py runs the linear recovery (see negacyclic_matrix, solve_mod), posts to encrypt/decrypt, encodes the slots back to the integer polynomial, and submits s to /recover: The cleaner, oracle-free v2 approach (the one that actually lands reliably) is the 3^8 brute force over the captured samples — using ckks.ring_mul/ring_sub and the |e| ≤ 3 bound: The captured ciphertexts used for this are in v1_sample.json / v1_decrypt.json and v2_sample.json / v2_decrypt.json (each _sample is a

```python
import itertools, ckks
from ckks import N, Q, encode, ring_mul, ring_add, ring_sub

def center(poly):
    return [((c + Q // 2) % Q) - Q // 2 for c in poly]

def brute(samples):          # samples: list of (b, a, values)
    for s in itertools.product((-1, 0, 1), repeat=N):
        if all(all(abs(x) <= 3 for x in
                   center(ring_sub(ring_add(b, ring_mul(a, list(s))), encode(v))))
               for (b, a, v) in samples):
            return list(s)
```

## Lessons Learned

- CKKS is not IND-CPA secure once decryptions leave the box. Returning the approximate m + e
- Noise flooding only protects the decrypt output. It does nothing for the encryption relation,
- Small key space beats clever math. A ternary secret of length 8 is 3^8 = 6561 guesses —
- Ring multiplication mod x^N + 1 is *negacyclic*: the wrap-around term flips sign. Get that sign

## Source

- Repository: `hax1ng/H7CTF-2026-Quals`
- Path: `crypto/loose-lips/README.md`
- Commit: `11c87f49008811ada1377f547849bdf95be885d7`
- URL: https://github.com/hax1ng/H7CTF-2026-Quals/blob/11c87f49008811ada1377f547849bdf95be885d7/crypto/loose-lips/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
