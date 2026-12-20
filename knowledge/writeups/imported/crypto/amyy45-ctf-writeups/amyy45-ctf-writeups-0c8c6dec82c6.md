# RSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-956717069E0DC1A2`
> Repository: amyy45/CTF-Writeups
> Original path: CTFs/Cryptography/RSA.md
> Source: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/RSA.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

Challenge Name: EVEN RSA CAN BE BROKEN??? Category: Cryptography Difficulty: Easy Platform: picoCTF Author: Michael Crotty Date: *08-01-26*

## Concept

Reproduce the documented solution for RSA and recover the flag.

## Objective

Reproduce the documented solution for RSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/4 snippets parsed; none executed.

## Indicators

- 1. Connect to the challenge instance
- 2. Collect multiple RSA moduli
- 3. Identify the vulnerability (Common Prime Factor)
- 3. Identify the vulnerability (Common Prime Factor) (command 2)

## Tools

netcat, openssl, pycryptodome

## Phases

### analysis: 1. Connect to the challenge instance

RSA modulus N Public exponent e = 65537 Ciphertext

```bash
nc verbal-sleep.picoctf.net 52950
```

### analysis: 2. Collect multiple RSA moduli

By reconnecting multiple times, different values of N and ciphertexts are collected. Example:

Documented artifact:
N1 = 14961025568381707387125353663146219912463269589348203844543270881382698093275622786467613135938450563505308234381110192495342502418154152456915922476359234
N2 = 23009412474569982810478714478331318094379137425528126094776672667566416745074149839363037418991398641163834232141077767313934392237905788266194149296099978

### analysis: 3. Identify the vulnerability (Common Prime Factor)

Perform the documented 3. Identify the vulnerability (Common Prime Factor) step.

Documented artifact:
N1 = p × q1
N2 = p × q2

### analysis: 3. Identify the vulnerability (Common Prime Factor) (command 2)

Perform the documented 3. Identify the vulnerability (Common Prime Factor) step.

```py
gcd(N1, N2) = p
```

### exploitation: 4. Recover the private key and decrypt

Once the shared prime is found: Factor N Compute Euler’s totient φ(N) Recover the private key d Decrypt the ciphertext Exploit script:

```py
import math
from Crypto.Util.number import long_to_bytes, inverse

# Collected RSA moduli
Ns = [
    14961025568381707387125353663146219912463269589348203844543270881382698093275622786467613135938450563505308234381110192495342502418154152456915922476359234,
    23009412474569982810478714478331318094379137425528126094776672667566416745074149839363037418991398641163834232141077767313934392237905788266194149296099978,
    14330641268358859711133955259679681785613215446851913174851624987285325839344842284579458508138708803047072169593126879966284999314989109121824335503098034
]

# Corresponding ciphertexts
Cs = [
    3058402194863139100174207027458377277545281503848871528781068757470243877200776031303614328327451432459911442288472651709120925839315053828724871701782879,
    2325292623211407226988294199884537380613530652601647104239143449436093684137574096634681467184765339117541758902920466851222296026405722095135913627081643,
    2582199491878153460211085659226838903006396396574031238204972813545443445727209648221677658394199169786903481172259682746793199214130186309684134397409723
]

e = 65537

# Step 1: Find shared prime using GCD
p = None
for i in range(len(Ns)):
    for j in range(i + 1, len(Ns)):
        g = math.gcd(Ns[i], Ns[j])
        if g != 1:
            p = g
            N = Ns[i]
            C = Cs[i]
            break
    if p:
        break

print("[+] Shared prime found")

# Step 2: Recover private key
q = N // p
phi = (p - 1) * (q - 1)
d = inverse(e, phi)

# Step 3: Decrypt ciphertext
m = pow(C, d, N)

# Step 4: Convert plaintext to bytes
print(long_to_bytes(m))
```

### flag_recovery: 🧩  4. Final Flag

Perform the documented 🧩  4. Final Flag step.

```bash
<REDACTED_FLAG>
```

## Source

- Repository: `amyy45/CTF-Writeups`
- Path: `CTFs/Cryptography/RSA.md`
- Commit: `fe174afe45358ae08abcbf1cceae030f7d01734f`
- URL: https://github.com/amyy45/CTF-Writeups/blob/fe174afe45358ae08abcbf1cceae030f7d01734f/CTFs/Cryptography/RSA.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
