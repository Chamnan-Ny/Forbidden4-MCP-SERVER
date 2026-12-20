# CTF Crypto - Exotic Algebraic Structures (Part 2) - Polynomial Coefficient Recovery via Vandermonde Linear System (X-MAS 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A420AA7F1554C077`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#polynomial-coefficient-recovery-via-vandermonde-linear-system-x-mas-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Oracle evaluates a hidden degree-n polynomial at n+1 points. Build the Vandermonde matrix of evaluation inputs and solve the linear system for coefficients; recovered polynomial reveals the secret constants.

## Concept

Apply the documented Polynomial Coefficient Recovery via Vandermonde Linear System (X-MAS 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Polynomial Coefficient Recovery via Vandermonde Linear System (X-MAS 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Oracle evaluates a hidden degree-n polynomial at n+1 points. Build the Vandermonde matrix of evaluation inputs and solve the linear system for coefficients; recovered polynomial re
- Polynomial Coefficient Recovery via Vandermonde Linear System (X-MAS 2018)

## Tools

python, sage, sympy

## Phases

### analysis: Recognize Polynomial Coefficient Recovery via Vandermonde Linear System (X-MAS 2018)

Oracle evaluates a hidden degree-n polynomial at n+1 points. Build the Vandermonde matrix of evaluation inputs and solve the linear system for coefficients; recovered polynomial reveals the secret constants.

### exploitation: Polynomial Coefficient Recovery via Vandermonde Linear System (X-MAS 2018)

Apply the documented polynomial coefficient recovery via vandermonde linear system (x-mas 2018) technique with challenge-specific parameters and inspect the result.

```python
from sympy import Matrix
pts = [(x_i, f(x_i)) for x_i in range(degree+1)]
A = Matrix([[pow(xi, k, p) if 'p' in globals() else xi**k for k in range(degree+1)] for xi, _ in pts])
b = Matrix([yi for _, yi in pts])
# Solve A * coeffs = b over field (mod p if p defined, else QQ)
coeffs = A.gauss_jordan_solve(b) if hasattr(A, 'gauss_jordan_solve') else A.LUsolve(b)
# For GF(p): use rref mod p helper as in modern-ciphers-3
```

### analysis: Polynomial Coefficient Recovery via Vandermonde Linear System (X-MAS 2018) (implementation 2)

Apply the documented polynomial coefficient recovery via vandermonde linear system (x-mas 2018) technique with challenge-specific parameters and inspect the result.

```python
from sage.all import matrix, vector, GF
pts = [(x_i, f(x_i)) for x_i in range(degree+1)]
A = matrix([[xi**k for k in range(degree+1)] for xi, _ in pts])
b = vector([yi for _, yi in pts])
coeffs = A.solve_right(b)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#polynomial-coefficient-recovery-via-vandermonde-linear-system-x-mas-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
