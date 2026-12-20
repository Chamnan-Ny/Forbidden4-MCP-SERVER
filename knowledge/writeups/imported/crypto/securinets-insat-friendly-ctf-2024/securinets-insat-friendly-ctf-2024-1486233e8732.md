# RSA 4 solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-00FF6FBE94C0AA48`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Crypto/RSA_4/RSA_4_solver.py
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Crypto/RSA_4/RSA_4_solver.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

Custom function to implement the Chinese Remainder Theorem #for i in range(len(moduli)): #for i in range(len(moduli)): Function to find the e-th root of a number using binary search

## Concept

Custom function to implement the Chinese Remainder Theorem #for i in range(len(moduli)): #for i in range(len(moduli)): Function to find the e-th root of a number using binary search

## Objective

Use the documented RSA 4 solver script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- RSA 4 solver
- crypto

## Tools

pycryptodome

## Phases

### analysis: Review the documented script

Custom function to implement the Chinese Remainder Theorem #for i in range(len(moduli)): #for i in range(len(moduli)): Function to find the e-th root of a number using binary search

**Expected:** The script's inputs and assumptions match the target.

### exploitation: RSA 4 solver

Run the documented RSA 4 solver script with challenge-specific values.

```python
from Crypto.Util.number import long_to_bytes

'''
Classic CRT vulnerability
'''

# Custom function to implement the Chinese Remainder Theorem
def custom_crt(moduli, remainders):
    M = 1  # Product of all moduli
    #for i in range(len(moduli)):
    for i in range(7):
        M *= moduli[i]

    result = 0
    #for i in range(len(moduli)):
    for i in range(7):#this work better and faster no need to thru every address
        Mi = M // moduli[i]  # M_i = M / n_i
        inv = pow(Mi, -1, moduli[i])  # Modular inverse of M_i mod n_i
        result += remainders[i] * Mi * inv  # Sum up the result according to CRT formula

    return result % M  # Final result modulo M

# Function to find the e-th root of a number using binary search
def int_nth_root(x, n):
    low, high = 0, x
    while low < high:
        mid = (low + high) // 2
        if mid ** n < x:
            low = mid + 1
        else:
            high = mid
    return low

# Step 1: Load the moduli and ciphertexts
moduli = []
ciphertexts = []

with open("keys.txt", "r") as f:
    moduli = [int(line.strip()) for line in f.readlines()]

with open("ciphertexts.txt", "r") as f:
    ciphertexts = [int(line.strip()) for line in f.readlines()]

e = 17

# Step 2: Use the custom CRT function to combine the ciphertexts
combined_ciphertext = custom_crt(moduli, ciphertexts)

# Step 3: Find the integer e-th root of the combined ciphertext
m = int_nth_root(combined_ciphertext, e)

# Step 4: Output the decrypted message
print("Decrypted message (m):", m)
print("Decrypted message (as bytes):", long_to_bytes(m))
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Crypto/RSA_4/RSA_4_solver.py`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Crypto/RSA_4/RSA_4_solver.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
