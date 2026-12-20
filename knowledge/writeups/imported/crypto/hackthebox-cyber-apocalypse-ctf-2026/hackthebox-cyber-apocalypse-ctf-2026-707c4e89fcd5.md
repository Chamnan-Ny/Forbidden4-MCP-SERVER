# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CEE112432AD11B99`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: crypto/The Ashen Field/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/crypto/The%20Ashen%20Field/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

The Ashen Field ​ 23rd July 2026 ​ Prepared By: w3th4nds ​ Challenge Author(s): rasti ​ Difficulty: Easy ​ Classification: Official

## Concept

The Ashen Field ​ 23rd July 2026 ​ Prepared By: w3th4nds ​ Challenge Author(s): rasti ​ Difficulty: Easy ​ Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Multivariate polynomial rings and quotient rings over finite fields.
- Familiarity with public-key HFE-style cryptosystems.
- Basic SageMath scripting and Groebner basis computation.
- Reading someone else's finite-field arithmetic closely enough to name it.

## Tools

python, sage

## Phases

### exploitation: Step 1: Read `source.sage`

Nothing here is disguised: a polynomial ring over GF(2) in n = 137 Boolean variables, a degree-n irreducible polynomial used to build an extension-field representation GF(2^137) symbolically, and a core map F(X) = X^(2q) + X^q + 1 = X^4 + X^2 + 1. That's the defining shape of Hidden Field Equations: an easy-to-invert low-degree map over a big field, wrapped in two secret affine transforms S and T so the public version looks like an opaque system of equations over the small field.

```sage
q = 2

def keygen(n):
    K = GF(q)
    R = PolynomialRing(K, [f"x{i}" for i in range(1, n+1)], n)
    ...
    Rv = S_A * vector(R, n, R.gens()) + S_B

    PRL. = PolynomialRing(R)
    g = PRL(PRK.irreducible_element(n))
    Q = PRL.quotient_ring(PRL.ideal([g]))

    F = PRL(Rv.list()[::-1])
    F = Q(F^(2*q) + F^q + 1)

    PK = vector(R, n, F.list()[::-1])
    return T_A * PK + T_B
```

### analysis: Step 2: Read `output.txt`

Three lines: the public key PK (137 polynomials, one per output bit), the encrypted 137-bit key as a list of 0/1 ints, and the AES-ECB-encrypted flag as hex. The exponents up to ^4 are exactly what F(X) = X^4 + X^2 + 1 would produce before Boolean reduction, more on that below.

**Expected:** $ head -c 200 output.txt
(x1^4 + x2^4 + x4^4 + x5^4 + x6^4 + x10^4 + x12^4 + x13^4 + x14^4 + x18^4 + x19^4 + x20^4 + x21^4 + x23^4 + x27^4 + x28^4 + x31^4 + x32^4 + x37^4 + x43^4 + x45^4 + x47^4 + x51^4 + x52^4 + x53^4 + x55^...

### analysis: Why the public key is quadratic despite a degree-4 core map

keygen builds PK by evaluating F(X) = X^(2q) + X^q + 1 on a symbolic field element whose "coefficients" are the (affine-transformed) input variables. Squaring is GF(2)-linear (Frobenius), so X^q and X^(2q) are each linear combinations of the input bits; their product-free sum stays low-degree once expressed back in the small field, and any cross terms introduced by the quotient-ring reduction modulo the degree-137 irreducible polynomial g only ever multiply together at most two of the original l

```python
def degree_reduction(sys_equations):
    for removedItem in ["^2", "^3", "^4"]:
        sys_equations = sys_equations.replace(removedItem, "")
    return sys_equations
```

**Expected:** The result is that every coefficient of PK, read off as a polynomial in x1, .

### analysis: The encryption itself

HFE is used here purely as a key encapsulation mechanism: the AES key is derived from KEY itself, not from the HFE ciphertext. Anyone who recovers the 137-bit KEY from encrypted_key gets the AES key for free and can decrypt the flag directly.

```python
N = 137
PK = keygen(N)

KEY = 
encrypted_key = encrypt(KEY, PK)          # PK evaluated at KEY's bits

AES_KEY = hashlib.sha256(str(KEY).encode()).digest()
enc_flag = AES.new(AES_KEY, AES.MODE_ECB).encrypt(pad(FLAG, 16))
```

### analysis: Stage 1 — Building the ideal

Each of the 137 public-key polynomials, minus the matching bit of encrypted_key, gives one equation that must vanish at the true KEY. sage.rings.ideal.FieldIdeal adds the x_i^2 - x_i relations for every variable, which is what pins the solution set to {0,1}^137 rather than some larger variety over GF(2)'s algebraic closure. This is exactly the "field ideal" trick behind most Boolean Groebner basis attacks: without it, the ideal describes far more solutions than the one that's actually 0/1-valued

```python
# thanks to
# https://github.com/falay/The-Attack-on-Hidden-Field-Equations-with-Improved-Grobner-Basis-Approach/blob/master/HFE.sage
def recover_plaintexts_grobner(PK, ciphertext):
    n = len(PK)
    equations = ",".join(f"{PK[i]}-{ciphertext[i]}" for i in range(n))
    variables = ",".join(f"x{i+1}" for i in range(n))

    Pring = PolynomialRing(GF(2), variables, order="lex")
    Pring.inject_variables(verbose=False)

    equations = degree_reduction(equations)
    I = Ideal(sage_eval(equations, locals=Pring.gens_dict()))
    J = I + sage.rings.ideal.FieldIdeal(Pring)
    gb = list(J.groebner_basis(algorithm='singular:std'))
    return fetch_solutions(gb)
```

### analysis: Stage 2 — Reading the answer out of the basis

With n equations and n unknowns and a lex Groebner basis, the system is expected to be (close to) fully triangularized: most basis polynomials reduce to x_i - c for a concrete bit c. Any polynomial that still shows up at degree 2 means that variable wasn't pinned down uniquely by the basis alone, so fetch_solutions brute-forces the small number of remaining free bits and re-substitutes to read off the rest, cheap since HFE's structure usually leaves only a handful of such variables, not all 137.

```python
def fetch_solutions(gb):
    quadratic_vars = [f.variable() for f in gb if f.degree() == 2]
    for vals in itertools.product([0, 1], repeat=len(quadratic_vars)):
        subs = dict(zip(quadratic_vars, vals))
        evaled = [f.subs(subs) for f in gb]
        soln_bits = [
            subs[VARS[i]] if len(R(e).monomials()) == 0 else int(len(e.coefficients()) % 2 == 0)
            for i, e in enumerate(evaled)
        ]
        yield "".join(map(str, soln_bits))
```

### flag_recovery: Stage 3 — From bits to key to flag

The bit order gets reversed (recovered_pt[::-1]) to undo the padding-then-reversal that encrypt() applied on the way in. Each candidate is tried as an AES key against the real ciphertext; the one that unpads cleanly is the flag. Against the shipped instance's output.txt, this recovers the 137-bit key, derives the AES key, and decrypts:

```python
PK, encrypted_key, enc_flag = open("output.txt").readlines()
PK = eval(PK.strip().replace("^", "**"))
encrypted_key = eval(encrypted_key.strip())
enc_flag = bytes.fromhex(enc_flag.strip())

for recovered_pt in recover_plaintexts_grobner(PK, encrypted_key):
    KEY_candidate = int(recovered_pt[::-1], 2)
    AES_KEY = hashlib.sha256(str(KEY_candidate).encode()).digest()
    cipher = AES.new(AES_KEY, AES.MODE_ECB)
    try:
        print(unpad(cipher.decrypt(enc_flag), 16))
    except:
        pass
```

**Expected:** output.

### flag_recovery: Stage 3 — From bits to key to flag (command 2)

The bit order gets reversed (recovered_pt[::-1]) to undo the padding-then-reversal that encrypt() applied on the way in. Each candidate is tried as an AES key against the real ciphertext; the one that unpads cleanly is the flag. Against the shipped instance's output.txt, this recovers the 137-bit key, derives the AES key, and decrypts:

```bash
<REDACTED_FLAG>
```

**Expected:** output.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `crypto/The Ashen Field/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/crypto/The%20Ashen%20Field/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
