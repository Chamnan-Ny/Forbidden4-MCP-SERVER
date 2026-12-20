# apbq-rsa-iv

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DFF7F89E41D38695`
> Repository: hax1ng/Sekai-CTF-2026
> Original path: crypto/apbq-rsa-iv/README.md
> Source: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/crypto/apbq-rsa-iv/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The official challenge text was not recorded. The challenge distributes a single Python generator script (apbq-rsa-iv.py) with the public values n, c, and hints embedded as a trailing comment. No separate output.txt or flag file is provided. apbq-rsa-iv is the fourth installment of the apbq RSA series (the lineage begins with apbq-rsa-i/apbq-rsa-ii from DownUnderCTF 2023). Each generation escalates the size of the hint coefficients specifically to break the previous generation's lattice solve. The generator: We are given three "hints", each an integer of the form with a_i, b_i < 4312 = 2624. The task is standard RSA: factor n, then decrypt c.

## Concept

Reproduce the documented solution for apbq-rsa-iv and recover the flag.

## Objective

Reproduce the documented solution for apbq-rsa-iv and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 7/7 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The modular orthogonal lattice — compressing 1648 bits to 284
- The modular orthogonal lattice — compressing 1648 bits to 284 (command 2)
- The modular orthogonal lattice — compressing 1648 bits to 284 (command 3)

## Tools

python, file, pycryptodome, sage, fpylll

## Phases

### analysis: Initial Analysis

Bit sizes set the stage for everything: Sanity checks — all negative, no free factor: gcd(h_i, n) = 1 for every i. gcd(h_i ± h_j, n) = 1 for every pair. FactorDB: composite, no known factors. The apbq structure h_i = a_i*p + b_i*q is the fingerprint of the series, so the natural first move is the predecessor's attack — and understanding *why it fails here* is what points to the intended solve.

Documented artifact:
n:            2047 bits
p, q:         1024 bits each
B = 4^312:    2^624   (coefficient bound)
a_i * p:      ~2^624 * ~2^1024 = ~2^1648
h_i:          1647-1649 bits (so h_i < n; hints are raw integers, not reduced mod n)

### analysis: The modular orthogonal lattice — compressing 1648 bits to 284

We cannot recover the 624-bit a_i / b_i directly, but we can extract structure from the hints via the lattice of vectors orthogonal to h *modulo n*: Seeding a 3×3 basis with h_2^{-1} mod n and LLL-reducing (mod_lattice in split_lattice.py) yields a basis matrix Z — rows of about 681 bits each — with the key property det(Z) = -n. Define two derived objects: M = Z · h / n. Z·h is divisible by n by construction, so M is an exact integer vector. Its coordinates are only ~282-285 bits — the first big

Documented artifact:
Λ = { z ∈ Z³ : z · h ≡ 0 (mod n) }

### analysis: The modular orthogonal lattice — compressing 1648 bits to 284 (command 2)

We cannot recover the 624-bit a_i / b_i directly, but we can extract structure from the hints via the lattice of vectors orthogonal to h *modulo n*: Seeding a 3×3 basis with h_2^{-1} mod n and LLL-reducing (mod_lattice in split_lattice.py) yields a basis matrix Z — rows of about 681 bits each — with the key property det(Z) = -n. Define two derived objects: M = Z · h / n. Z·h is divisible by n by construction, so M is an exact integer vector. Its coordinates are only ~282-285 bits — the first big

Documented artifact:
p·(Z·A) + q·(Z·B) = Z·h = n·M = p·q·M

### analysis: The modular orthogonal lattice — compressing 1648 bits to 284 (command 3)

We cannot recover the 624-bit a_i / b_i directly, but we can extract structure from the hints via the lattice of vectors orthogonal to h *modulo n*: Seeding a 3×3 basis with h_2^{-1} mod n and LLL-reducing (mod_lattice in split_lattice.py) yields a basis matrix Z — rows of about 681 bits each — with the key property det(Z) = -n. Define two derived objects: M = Z · h / n. Z·h is divisible by n by construction, so M is an exact integer vector. Its coordinates are only ~282-285 bits — the first big

Documented artifact:
U = Z·A / q     (~284-bit coordinates)
V = Z·B / p     (~284-bit coordinates)

### analysis: The split equations and the idempotent collapse

For each row i of C, let L_i(U) = (C·U)_i. Then: L_i(U) = -p·a_i (divisible by p) L_i(U) + h_i = q·b_i (divisible by q) Their product is divisible by n, giving three quadratic Coppersmith equations in the three small unknowns of U (|U_i| ~ 2^284 = n^0.139): These three equations are secretly the *same* equation. Because C = adj(Z) has rank 1 mod n, C[i][m] ≡ h_i · w_m (mod n) for a public vector w, so all three linear forms L_i(U) are proportional mod n to a single scalar s = w·U (mod n). The sp

Documented artifact:
f_i(U) = L_i(U) · (L_i(U) + h_i) = -n · a_i·b_i  ≡  0 (mod n)

**Expected:** s² - s ≡ 0 (mod n)

### analysis: Stage 1 — modular orthogonal lattice (`split_lattice.py`)

mod_lattice(h, n) builds the seed basis, LLL-reduces it, fixes the sign so det(Z) = -n, and returns Z, C = adj(Z), and M = Z·h/n: This module also holds the challenge constants (n, c, h) and the dict-based multivariate polynomial helpers (pmul, ppow, reduce_bal, monomials_leq, …) reused by the later stages. It observes M with bit lengths [282, 285, 284].

```python
def mod_lattice(hh, nn):
    inv = pow(hh[2], -1, nn)
    B = IntegerMatrix(3, 3)
    B[0,0] = 1; B[0,2] = (-hh[0]*inv) % nn
    B[1,1] = 1; B[1,2] = (-hh[1]*inv) % nn
    B[2,2] = nn
    LLL.reduction(B, delta=0.99)
    Z = [[int(B[i,j]) for j in range(3)] for i in range(3)]
    d = det3(Z)
    if d == nn:
        Z[0] = [-x for x in Z[0]]; d = -d
    assert d == -nn, d
    C = adj3(Z)
    M = [sum(Z[i][j]*hh[j] for j in range(3)) // nn for i in range(3)]
    return Z, C, M
```

**Expected:** returns Z, C = adj(Z), and M = Z·h/n: This module also holds the challenge constants (n, c, h) and the dict-based multivariate polynomial helpers (pmul, ppow, reduce_bal, monomials_leq, …) reused by the later stages.

### analysis: Stage 2 — build the monic idempotent lattice (`monic_idem.py`)

The breakthrough that makes the Coppersmith lattice tractable is turning the quadratic monic. Build the idempotent polynomial F(x) = (d·(off+x))² − d·(off+x) centered at the split box offset off, where d_j = -C[0][j]·h[0]^{-1} mod n, then multiply through by the inverse of the x_lead² coefficient mod n so the leading term becomes 1: For every monomial mm of total degree ≤ D, it picks the largest i ≤ m with x_lead^{2i} dividing mm and emits the row n^{m-i} · F^i · (mm / x_lead^{2i}), column-scale

```python
def build(m=4, D=8, lead=0, tight=True):
    Z, C, M = mod_lattice(h, n); off, Xs = tight_bounds(Z)
    d = get_d(C)                                   # d_j = -C[0][j]*h[0]^{-1} mod n
    coeff = [((di + n//2) % n) - n//2 for di in d]
    const = sum(d[j]*off[j] for j in range(3)); const = ((const + n//2) % n) - n//2
    L = linear_poly(coeff)
    if const: L[(0,0,0)] = const
    F = padd(pmul(L, L), pscale(L, -1))            # F = (d.U)^2 - (d.U)
    lm = [0,0,0]; lm[lead] = 2; lm = tuple(lm)
    inv = pow(F[lm] % n, -1, n)                    # make F monic in x_lead^2
    F = {mm: ((c*inv + n//2) % n) - n//2 for mm, c in F.items()}
    # ... triangular shift lattice: for each monomial, F^i * (mm / x_lead^{2i}) * n^{m-i}
```

### analysis: Stage 2 — build the monic idempotent lattice (`monic_idem.py`) (command 2)

The breakthrough that makes the Coppersmith lattice tractable is turning the quadratic monic. Build the idempotent polynomial F(x) = (d·(off+x))² − d·(off+x) centered at the split box offset off, where d_j = -C[0][j]·h[0]^{-1} mod n, then multiply through by the inverse of the x_lead² coefficient mod n so the leading term becomes 1: For every monomial mm of total degree ≤ D, it picks the largest i ≤ m with x_lead^{2i} dividing mm and emits the row n^{m-i} · F^i · (mm / x_lead^{2i}), column-scale

```bash
python3 monic_idem.py --m 5 --D 10 --lead 0 --outprefix monic_idem_m5_D10_l0
```

### analysis: Stage 3 — flatter reduction (external)

Reduce the .lat matrix with flatter (keeganryan/flatter, a fast high-quality lattice reducer beyond LLL) on a machine with SageMath + flatter installed (the reduction is heavy; a workstation with plenty of RAM is recommended): Many reduced rows come out at l1_bits ≈ 10230, just under the target bits(n^5) ≈ 10235 — so they are not merely ≡ 0 (mod n^5), they vanish over the integers at the small root. Serialize the best rows as sparse polynomials to monic_idem_m5_D10_l0_flat.json:

```bash
flatter -rhf 1.01 monic_idem_m5_D10_l0.lat monic_idem_m5_D10_l0.out
```

**Expected:** { "rows": [ {"terms": [[[2,0,0], 12345], [[1,1,0], -678], ...]}, ... ] }

### exploitation: Stage 4 — CRT-over-primes root recovery (`crt_solve_roots.sage`)

For each 16-bit prime pp, reconstruct the polynomials over GF(pp), take variety() (all roots at once), drop the two computable decoys, and CRT-lift the two genuine roots: Branches grow 2, 4, 8, … under CRT; once the modulus exceeds 4·max(Xs) the box prune kicks in (131072 → 42 candidates in the real run). For each survivor, U = x + off, Cu = C·U, and one gcd(Cu_i, n) yields p: Run it (from a machine with SageMath), pointing at the flatter output and its meta JSON: Trimmed output: The recovered f

```python
V = R.ideal(polys).variety()
roots = [tuple(Integer(sol[xs[i]]) for i in range(3)) for sol in V]
zroot = tuple((-off[i]) % pp for i in range(3))        # U = 0 decoy
mroot = tuple((M[i] - off[i]) % pp for i in range(3))  # U = M decoy
non = [r for r in roots if r != zroot and r != mroot]
# complement sanity: non[0] + non[1] ≡ M - 2*off (mod pp)
```

**Expected:** S [...] Xbits [282, 284, 284]
prime 65521 roots 4 non [(...), (...)]
modbits 17 branches 2
...
modbits 280 branches 131072
[pruning: 131072 -> 42]
...
FOUND_G 1211073454573682439703845389111392738079404671221217556186390232037297387152447781...
FLAG b''

### exploitation: Stage 4 — CRT-over-primes root recovery (`crt_solve_roots.sage`) (command 2)

For each 16-bit prime pp, reconstruct the polynomials over GF(pp), take variety() (all roots at once), drop the two computable decoys, and CRT-lift the two genuine roots: Branches grow 2, 4, 8, … under CRT; once the modulus exceeds 4·max(Xs) the box prune kicks in (131072 → 42 candidates in the real run). For each survivor, U = x + off, Cu = C·U, and one gcd(Cu_i, n) yields p: Run it (from a machine with SageMath), pointing at the flatter output and its meta JSON: Trimmed output: The recovered f

```python
Cu = [sum(Integer(C[i][j])*U[j] for j in range(3)) for i in range(3)]
for v in Cu:
    g = gcd(abs(v), Integer(n))
    if 1 < g < Integer(n):
        p = g; q = Integer(n)//p
        d = inverse_mod(65537, (p-1)*(q-1))
        flag = long_to_bytes(int(power_mod(Integer(c), d, Integer(n))))
```

**Expected:** S [...] Xbits [282, 284, 284]
prime 65521 roots 4 non [(...), (...)]
modbits 17 branches 2
...
modbits 280 branches 131072
[pruning: 131072 -> 42]
...
FOUND_G 1211073454573682439703845389111392738079404671221217556186390232037297387152447781...
FLAG b''

### exploitation: Stage 4 — CRT-over-primes root recovery (`crt_solve_roots.sage`) (command 3)

For each 16-bit prime pp, reconstruct the polynomials over GF(pp), take variety() (all roots at once), drop the two computable decoys, and CRT-lift the two genuine roots: Branches grow 2, 4, 8, … under CRT; once the modulus exceeds 4·max(Xs) the box prune kicks in (131072 → 42 candidates in the real run). For each survivor, U = x + off, Cu = C·U, and one gcd(Cu_i, n) yields p: Run it (from a machine with SageMath), pointing at the flatter output and its meta JSON: Trimmed output: The recovered f

```bash
sage crt_solve_roots.sage monic_idem_m5_D10_l0_flat.json 4
```

**Expected:** S [...] Xbits [282, 284, 284]
prime 65521 roots 4 non [(...), (...)]
modbits 17 branches 2
...
modbits 280 branches 131072
[pruning: 131072 -> 42]
...
FOUND_G 1211073454573682439703845389111392738079404671221217556186390232037297387152447781...
FLAG b''

## Lessons Learned

- The n^(2/3) threshold is a hard line. The apbq-ii lattice works only while the target
- The decoy obstruction is intrinsic, not a reduction-quality problem. The split product
- Make the quadratic monic. Multiplying the idempotent polynomial by the inverse of its
- CRT-over-primes as a Coppersmith escape hatch. When a Coppersmith system has known,
- variety() for root enumeration. Over GF(p) a 3-variable degree-10 system solves in

## Source

- Repository: `hax1ng/Sekai-CTF-2026`
- Path: `crypto/apbq-rsa-iv/README.md`
- Commit: `d9eb9564e1d098e3a45fd91d3ca91440300b73c6`
- URL: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/crypto/apbq-rsa-iv/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
