# Not TRUe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCBFB27D6D558B7C`
> Repository: ZimengXiong/picoCTF2026Writeups
> Original path: docs/problems/not-true.md
> Source: https://github.com/ZimengXiong/picoCTF2026Writeups/blob/28f0905621dfcba45df3da2f4f686054deadfcfc/docs/problems/not-true.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `lattice`
**Platform:** Unknown
**Difficulty:** 

## Description

We can see the weakness immediately in encrypt.py. The parameters are TINY: The secret polynomials are also deliberately short: Then key generation gives us the exact public-key structure: Encryption follows the standard NTRU pattern too: From just those snippets, we already know the important facts: the ring is Z[x] / (x^48 - 1) the public key is h = p * f^-1 * g mod q the secrets are very short the dimension is small It now becomes pratical to force a lattice attack. The generated public.txt shows us the instance we are solving: Once we have h, we can build a solver that builds the standard row-basis lattice using the circulant matrix of the public key: Then we reduce that lattice: The mos

## Concept

We can see the weakness immediately in encrypt.py. The parameters are TINY: The secret polynomials are also deliberately short: Then key generation gives us the exact public-key structure: Encryption follows the standard NTRU pattern too: From just those snippets, we already know the important facts: the ring is Z[x] / (x^48 - 1) the public key is h = p * f^-1 * g mod q the secrets are very short the dimension is small It now becomes pratical to force a lattice attack. The generated public.txt shows us the instance we are solving: Once we have h, we can build a solver that builds the standard row-basis lattice using the circulant matrix of the public key: Then we reduce that lattice: The mos

## Objective

Reproduce the documented solution for Not TRUe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)
- Solve (command 3)

## Tools

python

## Phases

### exploitation: Solve

We can see the weakness immediately in encrypt.py. The parameters are TINY: The secret polynomials are also deliberately short: Then key generation gives us the exact public-key structure: Encryption follows the standard NTRU pattern too: From just those snippets, we already know the important facts: the ring is Z[x] / (x^48 - 1) the public key is h = p * f^-1 * g mod q the secrets are very short the dimension is small It now becomes pratical to force a lattice attack. The generated public.txt s

```python
N = 48
p = 3
q = 509
```

**Expected:** N = 48
p = 3
q = 509
h = [311, 273, 153, 392, 105, 426, 45, 159, 421, 30, 404, 38, 313, 480, 37, 195, 82, 382, 236, 230, 340, 66, 199, 121, 279, 273, 271, 22, 270, 227, 26, 253, 213, 408, 323, 263, 283, 168, 88, 164, 383, 247, 5, 313, 150, 170, 89, 235]
ct = [[231, 6, 348, 205, ...], ...]
...
<REDACTED_FLAG>

### exploitation: Solve (command 2)

We can see the weakness immediately in encrypt.py. The parameters are TINY: The secret polynomials are also deliberately short: Then key generation gives us the exact public-key structure: Encryption follows the standard NTRU pattern too: From just those snippets, we already know the important facts: the ring is Z[x] / (x^48 - 1) the public key is h = p * f^-1 * g mod q the secrets are very short the dimension is small It now becomes pratical to force a lattice attack. The generated public.txt s

```python
def gen_poly():
    return R([randint(-1,1) for _ in range(N)])
```

**Expected:** N = 48
p = 3
q = 509
h = [311, 273, 153, 392, 105, 426, 45, 159, 421, 30, 404, 38, 313, 480, 37, 195, 82, 382, 236, 230, 340, 66, 199, 121, 279, 273, 271, 22, 270, 227, 26, 253, 213, 408, 323, 263, 283, 168, 88, 164, 383, 247, 5, 313, 150, 170, 89, 235]
ct = [[231, 6, 348, 205, ...], ...]
...
<REDACTED_FLAG>

### exploitation: Solve (command 3)

We can see the weakness immediately in encrypt.py. The parameters are TINY: The secret polynomials are also deliberately short: Then key generation gives us the exact public-key structure: Encryption follows the standard NTRU pattern too: From just those snippets, we already know the important facts: the ring is Z[x] / (x^48 - 1) the public key is h = p * f^-1 * g mod q the secrets are very short the dimension is small It now becomes pratical to force a lattice attack. The generated public.txt s

```python
def generate_keys():
    while True:
        f = gen_poly()
        g = gen_poly()
        try:
            f_p_inv = R_modp(f)**-1
            f_q_inv = R_modq(f)**-1
            break
        except:
            continue

    h = R_modq(p*(f_q_inv*g))
    private_key = (f, g, f_p_inv, f_q_inv)
    public_key = h
    return public_key, private_key
```

**Expected:** N = 48
p = 3
q = 509
h = [311, 273, 153, 392, 105, 426, 45, 159, 421, 30, 404, 38, 313, 480, 37, 195, 82, 382, 236, 230, 340, 66, 199, 121, 279, 273, 271, 22, 270, 227, 26, 253, 213, 408, 323, 263, 283, 168, 88, 164, 383, 247, 5, 313, 150, 170, 89, 235]
ct = [[231, 6, 348, 205, ...], ...]
...
<REDACTED_FLAG>

## Source

- Repository: `ZimengXiong/picoCTF2026Writeups`
- Path: `docs/problems/not-true.md`
- Commit: `28f0905621dfcba45df3da2f4f686054deadfcfc`
- URL: https://github.com/ZimengXiong/picoCTF2026Writeups/blob/28f0905621dfcba45df3da2f4f686054deadfcfc/docs/problems/not-true.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
