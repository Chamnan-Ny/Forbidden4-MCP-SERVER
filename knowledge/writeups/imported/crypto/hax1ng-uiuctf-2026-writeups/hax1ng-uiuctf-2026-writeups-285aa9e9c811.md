# D-Side Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5D3D6D672BA66EF4`
> Repository: hax1ng/uiuctf-2026-writeups
> Original path: crypto/d-side/README.md
> Source: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/crypto/d-side/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The important part of chal.sage is: There are 64 serialized j-invariants in total: one from initial_edge(); 32 constrained moves; 31 ordinary forward moves. We are given only the final j, IV, and ciphertext. To decrypt the flag, we need every intermediate j in exactly the right order.

## Concept

Reproduce the documented solution for D-Side Writeup and recover the flag.

## Objective

Reproduce the documented solution for D-Side Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- TL;DR
- What the challenge is doing
- The distance oracle
- Solver

## Tools

python, pycryptodome, sage

## Phases

### analysis: TL;DR

The challenge builds a secret 64-edge walk through a graph of Drinfeld modules, serializes the j-invariant at every stop, hashes the whole path with SHA-256, and uses that hash as an AES-CTR key. Trying every walk is hopeless. The useful trick is to replace the challenge's edge variables with normalized coordinates called A and B. In those coordinates every edge satisfies the pleasantly small equation \[ (A^4+uB)(A+uB^4)=1. \] That lets us enumerate possible two-edge predecessors without destroy

**Expected:** 8fd3109dd1fc1a29f584987b779a3a50d1f90153bed4dd2ab42a104dee29711e
...

### analysis: What the challenge is doing

The important part of chal.sage is: There are 64 serialized j-invariants in total: one from initial_edge(); 32 constrained moves; 31 ordinary forward moves. We are given only the final j, IV, and ciphertext. To decrypt the flag, we need every intermediate j in exactly the right order.

```python
g, a = initial_edge()
path = [_serialize_j(j_invariant(g))]

for i in range(32):
    edges = forward_edges(g, a, True)
    g, a = edges[secrets.randbelow(q - 1)]
    path.append(_serialize_j(j_invariant(g)))

    if i + 1 < 32:
        g, a = secrets.choice(forward_edges(g, a))
        path.append(_serialize_j(j_invariant(g)))

key = hashlib.sha256(b"".join(path)).digest()
ct = AES.new(key, AES.MODE_CTR, nonce=b"", initial_value=iv).encrypt(flag)
```

### analysis: The distance oracle

This is the most mathematical part, but the basic idea is simple: Convert the module into a number whose continued fraction tells us how far its vertex is from the root of the tree. For \[ \phi_T=T+g\tau+\tau^2, \] the nonzero \(T\)-torsion lines are represented by roots of \[ h^5+gh+T=0. \] Choose two independent roots \(h_0,h_1\), and choose \(\delta_i\) satisfying \[ \delta_i^3=h_i. \] The formal Drinfeld logarithm is \[ \log_\phi(z)=\\beta_nz^{4^n}, \qquad \beta_0=1. \] Its coeff

**Expected:** 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 10, 10, 8

### exploitation: Solver

I copied util.sage to util120.sage and changed its first precision setting from 800 to 120. That was plenty for the 12 serialized coefficients while making root finding much faster. This is the solver used to recover the path: Run it with Sage: The important final output is:

```python
load("util120.sage")

import hashlib
import time
from Crypto.Cipher import AES

def geometric_inverse(d):
    """Truncated 1/(1 + u^d), with plus = minus in characteristic two."""
    return sum(u^(i*d) for i in range(1 + 120//d))

def period_distance(g):
    # Representatives of the five nonzero T-torsion lines.
    hs = _puiseux_roots(A^5 + g*A + T)

    # Compute (h1/h0)^(1/3) coefficient by coefficient.
    ratio = hs[1] / hs[0]
    ratio_prec = int(floor(ratio.precision_absolute()))
    y0 = [x for x in k if x^3 == ratio[0]][0]
    coeffs = [y0]

    for n in range(1, ratio_prec):
        correction = k.zero()
        for j in range(n//2 + 1):
            i = n - 2*j
            if i == n:
                continue
            if i = 2:
            numerator += beta[n-2]

        d = 4^n - 1
        inverse_denominator = u^(4^n) * geometric_inverse(d)
        beta.append(numerator * inverse_denominator)

    # log(delta) = delta * L(h), where h = delta^3.
    L = []
    for h in hs[:2]:
        value = sum(
            beta[n] * h^((4^n - 1)//3)
            for n in range(len(beta))
        )
        L.append(value)

    z = delta_ratio * L[1] / L[0]

    # Local-field continued fraction.
    degree_sum = 0
    for _ in range(100):
        polynomial_part = R.zero()
        for exponent in range(int(z.valuation()), 1):
            polynomial_part += z[exponent] * u^exponent

        if not polynomial_part.is_zero():
            degree_sum += max(0, -int(polynomial_part.valuation()))

        remainder = z - polynomial_part

        # A mathematically zero remainder appears as a tiny high-valuation
        # tail because the input series has finite precision.
        if (remainder.is_zero() or
                remainder.valuation() >= z.precision_absolute() - 4):
            return 2*degree_sum, z.precision_absolute()

        z = 1/remainder

    raise RuntimeError("continued fraction did not terminate")

def g_from_B(b):
    return u^(QQ(1)/5) * (b + u^3*b^16)

def g_from_A(a):
    return u^(-QQ(16)/5) * (a^16 + u^3*a)

def normalized_two_hop_candidates(current_b):
    candidates = []

    a_roots = _puiseux_roots(
        (A^4 + u*current_b) * (A + u*current_b^4) - 1
    )

    for a in a_roots:
        b_roots = _puiseux_roots(
            (a^4 + u*A) * (a + u*A^4) - 1
        )

        # Remove the root that returns to current_b.
        back_index = max(
            range(len(b_roots)),
            key=lambda i: (b_roots[i] - current_b).valuation()
        )
        b_roots.pop(back_index)

        # Negative valuation is the escape branch.
        for b in b_roots:
            if b.valuation() >= 0:
                candidates.append((a, b))

    return candidates

# Parse the disclosed endpoint j.
j_text = [
    line[4:].strip()
    for line in open("out")
    if line.startswith("j = ")
][0]

j_final = sage_eval(
    j_text,
    locals={"c": k.gen(), "u": u, "O": O}
)

# Lift one fifth root g of j. Since v(j) = 6, v(g) = 6/5.
lead_root = [
    x for x in k
    if x^5 == j_final[j_final.valuation()]
][0]

g_final = _newton_lift(
    A^5 - j_final,
    R(lead_root)*u^(QQ(6)/5),
    40
)

# Solve g = s + s^16 by fixed-point iteration.
s_final = R.zero().add_bigoh(g_final.precision_absolute())
for _ in range(3):
    s_final = g_final + s_final^16

current_b = s_final / u^(QQ(1)/5)

# Recover B64, A63, B62, ..., A3, B2 in reverse order.
reverse_path = [("B", current_b)]

for depth in range(64, 2, -2):
    print(f"=== DEPTH {depth}", flush=True)
    started = time.time()
    parent = None

    for index, (a, candidate_b) in enumerate(
            normalized_two_hop_candidates(current_b)):
        distance, margin = period_distance(g_from_B(candidate_b))
        print(index, distance, margin, flush=True)

        if distance == depth - 2:
            parent = (a, candidate_b)
            print("found in", time.time() - started, "seconds", flush=True)
            break

    if parent is None:
        raise RuntimeError(f"parent not found at depth {depth}")

    a, current_b = parent
    reverse_path.extend([("A", a), ("B", current_b)])

# The initial depth-one A-coordinate is constant, up to fifth-root scaling.
start_a = None
for a in _puiseux_roots(
        (A^4 + u*current_b) * (A + u*current_b^4) - 1):
    if (a - R(a[0])).is_zero():
        start_a = a
        break

if start_a is None:
    raise RuntimeError("constant starting A was not found")

reverse_path.append(("A", start_a))
path = list(reversed(reverse_path))
assert len(path) == 64

# Rebuild and serialize ever
```

**Expected:** PATHLEN 64
KEY 8fd3109dd1fc1a29f584987b779a3a50d1f90153bed4dd2ab42a104dee29711e
PLAINTEXT b''

### exploitation: Solver (command 2)

I copied util.sage to util120.sage and changed its first precision setting from 800 to 120. That was plenty for the 12 serialized coefficients while making root finding much faster. This is the solver used to recover the path: Run it with Sage: The important final output is:

```bash
sage-run solve_period_norm.sage
```

**Expected:** PATHLEN 64
KEY 8fd3109dd1fc1a29f584987b779a3a50d1f90153bed4dd2ab42a104dee29711e
PLAINTEXT b''

### analysis: Independent crypto check

I saved the 64 serialized path entries one per line. This small Python snippet independently recomputes the hash and decrypts the ciphertext: Output:

```python
from hashlib import sha256
from pathlib import Path
from Crypto.Cipher import AES

entries = Path("path_serialized.txt").read_bytes().splitlines()
assert len(entries) == 64

key = sha256(b"".join(entries)).digest()
iv = bytes.fromhex("08b3e31e10d3e4f35aa3265a2516f142")
ct = bytes.fromhex(
    "8f964b3d26b49ebfc0abe1762d66922e"
    "5b206eb1a3bd9b229aba585bac9185f2"
)

flag = AES.new(
    key,
    AES.MODE_CTR,
    nonce=b"",
    initial_value=int.from_bytes(iv, "big")
).decrypt(ct)

print(key.hex())
print(flag)
```

**Expected:** 8fd3109dd1fc1a29f584987b779a3a50d1f90153bed4dd2ab42a104dee29711e
b''

## Source

- Repository: `hax1ng/uiuctf-2026-writeups`
- Path: `crypto/d-side/README.md`
- Commit: `b3ee08da5a04db5828617505e4af432a7508dd9d`
- URL: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/crypto/d-side/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
