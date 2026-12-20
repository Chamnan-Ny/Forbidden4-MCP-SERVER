# m0leCon CTF 2021 Teaser — Alternating key exchange

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F860BE66C2EE3512`
> Repository: C4T-BuT-S4D/m0leCon-2021-writeups
> Original path: crypto/Alternating key exchange/README.md
> Source: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/crypto/Alternating%20key%20exchange/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

First of all, let's analyze the source code. It looks like an analogue of Diffie-Hellman key exchange, but slightly different. It also uses the public keys for _users_ A and B, the private keys for them and the shared key. The main difference is in math operations: the classical Diffie-Hellman is based on the discrete logarithm problem, but there is nothing like this in the source code. Instead the challenge initializes an alternating group of degree n and does some operations with its elements. After the imitation of the key exchange, the challenge encrypts the flag using AES cipher with the derived shared key K. So, our goal is to get K and decrypt the flag. Initially I thought about a wea

## Concept

First of all, let's analyze the source code. It looks like an analogue of Diffie-Hellman key exchange, but slightly different. It also uses the public keys for _users_ A and B, the private keys for them and the shared key. The main difference is in math operations: the classical Diffie-Hellman is based on the discrete logarithm problem, but there is nothing like this in the source code. Instead the challenge initializes an alternating group of degree n and does some operations with its elements. After the imitation of the key exchange, the challenge encrypts the flag using AES cipher with the derived shared key K. So, our goal is to get K and decrypt the flag. Initially I thought about a wea

## Objective

Reproduce the documented solution for m0leCon CTF 2021 Teaser — Alternating key exchange and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, dig, pycryptodome, sage

## Phases

### exploitation: Solution

First of all, let's analyze the source code. It looks like an analogue of Diffie-Hellman key exchange, but slightly different. It also uses the public keys for _users_ A and B, the private keys for them and the shared key. The main difference is in math operations: the classical Diffie-Hellman is based on the discrete logarithm problem, but there is nothing like this in the source code. Instead the challenge initializes an alternating group of degree n and does some operations with its elements.

```python
K = A^(-1) * B^(-1) * A * B
```

### exploitation: Solution (command 2)

First of all, let's analyze the source code. It looks like an analogue of Diffie-Hellman key exchange, but slightly different. It also uses the public keys for _users_ A and B, the private keys for them and the shared key. The main difference is in math operations: the classical Diffie-Hellman is based on the discrete logarithm problem, but there is nothing like this in the source code. Instead the challenge initializes an alternating group of degree n and does some operations with its elements.

Documented artifact:
m! / ((m / 2)! * (m / 2)!) = 
= 42! / (21! * 21!) = 
= 538257874440

### exploitation: Solution (command 3)

First of all, let's analyze the source code. It looks like an analogue of Diffie-Hellman key exchange, but slightly different. It also uses the public keys for _users_ A and B, the private keys for them and the shared key. The main difference is in math operations: the classical Diffie-Hellman is based on the discrete logarithm problem, but there is nothing like this in the source code. Instead the challenge initializes an alternating group of degree n and does some operations with its elements.

```python
A = mul(pub_a[i] ^ eps_a[i] for i in range(m))

A1 = mul(pub_a[i] ^ eps_a[i] for i in range(0, m // 2))
A2 = mul(pub_a[i] ^ eps_a[i] for i in range(m // 2, m))

A = A1 * A2
```

## Source

- Repository: `C4T-BuT-S4D/m0leCon-2021-writeups`
- Path: `crypto/Alternating key exchange/README.md`
- Commit: `006d5729cbe09da71fe07346b7fcaa90d97010fd`
- URL: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/crypto/Alternating%20key%20exchange/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
