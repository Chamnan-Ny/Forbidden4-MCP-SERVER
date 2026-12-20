# CTF Reverse - Competition-Specific Patterns (Part 3) - Multi-Modulus CRT Keygen with Matrix Lookup Password (Pragyan CTF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABCE3BD1619426AB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#multi-modulus-crt-keygen-with-matrix-lookup-password-pragyan-ctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Super Secure Vault): main asks for a numeric key (<= 30 digits) and checks it against five independent modular equations derived from slicing a hardcoded big number N = "27644437104591489104652716127" into [27644437, 10459, 1489, 1046527, 16127]:

## Concept

Apply the documented Multi-Modulus CRT Keygen with Matrix Lookup Password (Pragyan CTF 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Multi-Modulus CRT Keygen with Matrix Lookup Password (Pragyan CTF 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Super Secure Vault): main asks for a numeric key (<= 30 digits) and checks it against five independent modular equations derived from slicing a hardcoded big number N = "276444371
- Multi-Modulus CRT Keygen with Matrix Lookup Password (Pragyan CTF 2019)

## Tools

python

## Phases

### analysis: Recognize Multi-Modulus CRT Keygen with Matrix Lookup Password (Pragyan CTF 2019)

(Super Secure Vault): main asks for a numeric key (<= 30 digits) and checks it against five independent modular equations derived from slicing a hardcoded big number N = "27644437104591489104652716127" into [27644437, 10459, 1489, 1046527, 16127]:

### exploitation: Multi-Modulus CRT Keygen with Matrix Lookup Password (Pragyan CTF 2019)

Apply the documented multi-modulus crt keygen with matrix lookup password (pragyan ctf 2019) technique with challenge-specific parameters and inspect the result.

Documented artifact:
key mod 27644437 == 213
key mod 10459    == 229
key mod 1489     == 25
key mod 1046527  == 83
key mod 16127    == 135

### analysis: Multi-Modulus CRT Keygen with Matrix Lookup Password (Pragyan CTF 2019) (implementation 2)

Apply the documented multi-modulus crt keygen with matrix lookup password (pragyan ctf 2019) technique with challenge-specific parameters and inspect the result.

```python
# Round 1: index = 100*(10*d0 + d1) + 10*d_mid + d_mid+1
# Round 2: index = 100*((10*d0+d1)**2 % 97) + ((10*d_mid+d_mid+1)**2 % 97)
password = b""
v8, v10 = 0, len(v12) // 2
while v8 < len(v12) // 2:
    idx = 100 * (10*v12[v8] + v12[v8+1]) + 10*v12[v10] + v12[v10+1]
    password += bytes([matrix[idx]]); v8 += 2; v10 += 2
v9, v11 = 0, len(v12) // 2
while v9 < len(v12) // 2:
    a = 10*v12[v9] + v12[v9+1]; b = 10*v12[v11] + v12[v11+1]
    password += bytes([matrix[100*(a*a % 97) + b*b % 97]])
    v9 += 2; v11 += 2
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#multi-modulus-crt-keygen-with-matrix-lookup-password-pragyan-ctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
