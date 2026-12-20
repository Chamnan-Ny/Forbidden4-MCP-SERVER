# Rocinate Revenge — write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEA8229D0C03826A`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Cryptography/Rocinate Revenge/Rocinate Revenge.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Rocinate%20Revenge/Rocinate%20Revenge.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The archive's SHA-256 is: The relevant generator is: Here s is the flag interpreted as a big-endian integer, N = p*q, and there are 100 samples. The supplied modulus has 2047 bits. Using indices starting at zero, the public values satisfy: \[ r_{i+1}=(a r_i+b)\bmod N, \] \[ Z_i=r_i\,(s^{C_i}\bmod N). \] The multiplication producing Z_i is not reduced modulo N. Once a nonce is known, exact integer division reveals the corresponding modular power of the flag. The T_i = r_i^e mod N values initially suggest a related-message attack. However, e is hidden. The successful attack uses a, b, N, Z, and C; it does not use T.

## Concept

The archive's SHA-256 is: The relevant generator is: Here s is the flag interpreted as a big-endian integer, N = p*q, and there are 100 samples. The supplied modulus has 2047 bits. Using indices starting at zero, the public values satisfy: \[ r_{i+1}=(a r_i+b)\bmod N, \] \[ Z_i=r_i\,(s^{C_i}\bmod N). \] The multiplication producing Z_i is not reduced modulo N. Once a nonce is known, exact integer division reveals the corresponding modular power of the flag. The T_i = r_i^e mod N values initially suggest a related-message attack. However, e is hidden. The successful attack uses a, b, N, Z, and C; it does not use T.

## Objective

Reproduce the documented solution for Rocinate Revenge — write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. What the challenge publishes
- 4. Keep the polynomial degrees manageable
- 6. Remove the nonces and recover the flag
- 7. Verification and reproduction

## Tools

python

## Phases

### analysis: 1. What the challenge publishes

The archive's SHA-256 is: The relevant generator is: Here s is the flag interpreted as a big-endian integer, N = p*q, and there are 100 samples. The supplied modulus has 2047 bits. Using indices starting at zero, the public values satisfy: \[ r_{i+1}=(a r_i+b)\bmod N, \] \[ Z_i=r_i\,(s^{C_i}\bmod N). \] The multiplication producing Z_i is not reduced modulo N. Once a nonce is known, exact integer division reveals the corresponding modular power of the flag. The T_i = r_i^e mod N values initially

```python
r = secrets.randbelow(N)
Rs = [r]
e = secrets.randbelow(N)
a, b = secrets.randbelow(N), secrets.randbelow(N)

for _ in range(n - 1):
    Rs.append((a * Rs[-1] + b) % N)

Cs = [secrets.randbelow(N) for _ in range(n)]
Zs = [ri * pow(s, ci, N) for ri, ci in zip(Rs, Cs)]
Ts = [pow(ri, e, N) for ri in Rs]
print(a, b, N, Zs, Cs, Ts)
```

**Expected:** 78540bed7e1e9fbe4deb67f710abde453b7fd87116fda6c61360749c735d9101

### analysis: 4. Keep the polynomial degrees manageable

Any exact relation works algebraically, but large coefficients create enormous polynomials. The relevant degree bound is: \[ D(k)=\max\left(\<REDACTED_FLAG>k_i,\<REDACTED_FLAG>(-k_i)\right). \] I used lattice reduction to find short relations. A standard construction uses rows of the form: \[ (e_i,\ M C_i), \] where e_i is a coordinate unit vector and M is a large integer. A lattice vector is therefore (k, M*sum(k_i*C_i)). Reduced vectors whose last coordinate is zero give exact relations. Every selecte

**Expected:** 23,939,964
24,671,009

### flag_recovery: 6. Remove the nonces and recover the flag

With r_0 known, regenerate all 100 LCG states. Because the published products were unreduced, compute: \[ m_i=Z_i/r_i=s^{C_i}\bmod N \] using exact integer division. The verifier requires Z_i % r_i == 0 and 0 <= m_i < N for every sample. The first two challenge exponents are coprime: \[ \gcd(C_0,C_1)=1. \] Extended Euclid gives integers u and v satisfying: \[ uC_0+vC_1=1. \] Therefore: \[ m_0^u m_1^v \equiv s^{uC_0+vC_1} \equiv s\pmod N. \] The flag integer is smaller than N, so this residue is

```python
g, u, v = extended_gcd(C[0], C[1])
assert g == 1
s = pow(masks[0], u, N) * pow(masks[1], v, N) % N
assert all(pow(s, c, N) == m for c, m in zip(C, masks))
flag = s.to_bytes((s.bit_length() + 7) // 8, 'big')
```

### analysis: 7. Verification and reproduction

The completed recovery checked: The original archive's SHA-256. Both exact integer relations against the 100 public challenges. Exact division of every Z_i by its regenerated nonce. The range of every recovered modular power. pow(s, C_i, N) == Z_i // r_i for all 100 samples. The decoded flag's <REDACTED_FLAG>

```bash
sh build.sh
python3 solve.py /path/to/rocinate-revenge.zip
```

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Cryptography/Rocinate Revenge/Rocinate Revenge.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Rocinate%20Revenge/Rocinate%20Revenge.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
