# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA06019A83B37940`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: crypto/Prelim/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Prelim/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Prelim ​ 6th March 2025 ​ Prepared By: rasti ​ Challenge Author(s): blupper ​ Difficulty: Easy

## Concept

The difficulty of decrypting in the context of RSA, which is very similar, is that of computing the order of the group. But in this case we are working in the Symmetric group $<REDACTED_FLAG>$, and its order can easily be calculated as $\varphi = 4919!$ (factorial). $4919!$ is very large, but not too large to compute. But if we want to speed up the script we can instead use $\varphi = \text{lcm}(1, 2, 3, ..., 4919)$, it's a divisor of $4919!$ but one which no element has an order greater than.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ability to recognize the binary exponentiation algorithm
- Ability to recognize the symmetric group from an implementation
- Basic understanding of group theory and/or the ideas behind RSA

## Tools

python, pycryptodome

## Phases

### exploitation: Exploitation

Knowing the order of the group $\varphi$ we can compute the multiplicative inverse of the public exponent modulo the order of the group. This is the private exponent $d$ such that $e d \equiv 1 \<REDACTED_FLAG>$, which allows us to compute $c^d = m^{e d} = m$, recovering $m$. We can keep the original implementations of scramble and super_scramble, but rename them to mul and exp to be more clear We then load the data from out.txt Then we can use the above theory to calculate $m$ And lastly we decry

```python
from random import shuffle

def mul(a, b):
    return [b[a[i]] for i in range(n)]

def exp(a, e):
    b = one
    while e:
        if e & 1:
            b = mul(b, a)
        a = mul(a, a)
        e >>= 1
    return b
```

### exploitation: Exploitation (command 2)

Knowing the order of the group $\varphi$ we can compute the multiplicative inverse of the public exponent modulo the order of the group. This is the private exponent $d$ such that $e d \equiv 1 \<REDACTED_FLAG>$, which allows us to compute $c^d = m^{e d} = m$, recovering $m$. We can keep the original implementations of scramble and super_scramble, but rename them to mul and exp to be more clear We then load the data from out.txt Then we can use the above theory to calculate $m$ And lastly we decry

```python
from ast import literal_eval
with open('tales.txt') as f:
    c = literal_eval(f.readline().split('=')[1])
    enc_flag = bytes.fromhex(literal_eval(f.readline().split('=')[1]))
```

### exploitation: Exploitation (command 3)

Knowing the order of the group $\varphi$ we can compute the multiplicative inverse of the public exponent modulo the order of the group. This is the private exponent $d$ such that $e d \equiv 1 \<REDACTED_FLAG>$, which allows us to compute $c^d = m^{e d} = m$, recovering $m$. We can keep the original implementations of scramble and super_scramble, but rename them to mul and exp to be more clear We then load the data from out.txt Then we can use the above theory to calculate $m$ And lastly we decry

```python
n = 0x1337
e = 0x10001
one = list(range(n))
m = exp(c, pow(e, -1, lcm(*range(1, n+1))))
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `crypto/Prelim/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Prelim/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
