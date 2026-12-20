# ASIS CTF Finals 2018

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45FF16C8B4F2BBD7`
> Repository: VoidHack/write-ups
> Original path: ASIS CTF Finals 2018/crypto/Ariogen/README.md
> Source: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/ASIS%20CTF%20Finals%202018/crypto/Ariogen/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** ASIS CTF Finals 2018
**Difficulty:** 

## Description

Category: | Points: | Writeup Author Crypto | 273 | MiKHalyCH, keltecc Description: looks a bit weird? let's have a crack at it! nc {target_ip} 36032

## Concept

Category: | Points: | Writeup Author Crypto | 273 | MiKHalyCH, keltecc Description: looks a bit weird? let's have a crack at it! nc {target_ip} 36032

## Objective

Reproduce the documented solution for ASIS CTF Finals 2018 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- First step
- Second step
- Third step

## Tools

netcat, gmpy2

## Phases

### exploitation: Solution

We have two functions:

```py
def makekey(nbit):
    fprime = gmpy2.next_prime(2 ** nbit)
    D = getRandomRange(1, nbit**3)
    p = gmpy2.next_prime(fprime + D)
    q = getPrime(nbit)
    pubkey = (0x10001, int(p*q)) 
    return p, pubkey

def encrypt(m, pubkey):
    m = bytes_to_long(m)
    e, n = pubkey
    assert m < n
    while True:
        r = random.randint(1, n - 1)
        if gmpy2.gcd(r, n) == 1:
            c = (pow(r, e, n**2) * (r**2 + m*n)) % n ** 2   
            break
    return r, c
```

### analysis: First step

Firstly we need to understand, how to reverse crypto algorythm. We can try to make it step by step:

```py
n_2 = n*n
r_e = pow(r, e, n**2)

c = r_e * (r**2 + m*n)) % n_2
c * inverse(r_e, n**2) % n_2 = (r**2 + m*n)) # beacuse right part is always lower then n_2
(c * inverse(r_e, n**2) - r**2) % n_2 = m*n
((c * inverse(r_e, n**2) - r**2) % n_2) // n = m
```

### analysis: Second step

So lets rearrange c: From this equation we can understand that c % n = (r(e+2) + (m * n * re)) % n = r (e+2) % n. Left part can be easy calculated. But what about right part???

Documented artifact:
c = (r**e * (r**2 + m*n)) % n**2
c = (r**e * (r**2) + (m * n * r**e) % n**2
c = (r**(e+2) + (m * n * r**e)) % n**2

### analysis: Third step

pow(r, e+2, n) = c % n looks like the classic RSA: pow(m, e, N) = c. To decrypt it, we need to know private key d: m = pow(c, d, N). d = inverse(e, phi) = inverse(e, (p-1)*(q-1)). Now we need to find factorisation of n. Let's look at makekey function: We can try to collect a database of generated pubkeys and calculate gcd of current and old N's. If gcd(cur_N, old_N) != 1 than it would be equal to p. After that we can factorise N and calculate r:

```py
fprime = gmpy2.next_prime(2 ** nbit)
D = getRandomRange(1, nbit**3)
p = gmpy2.next_prime(fprime + D)
```

### analysis: Third step (command 2)

pow(r, e+2, n) = c % n looks like the classic RSA: pow(m, e, N) = c. To decrypt it, we need to know private key d: m = pow(c, d, N). d = inverse(e, phi) = inverse(e, (p-1)*(q-1)). Now we need to find factorisation of n. Let's look at makekey function: We can try to collect a database of generated pubkeys and calculate gcd of current and old N's. If gcd(cur_N, old_N) != 1 than it would be equal to p. After that we can factorise N and calculate r:

```py
d = inverse(e+2, (p-1)*(q-1))
r = pow(c % n, d, n)
```

## Source

- Repository: `VoidHack/write-ups`
- Path: `ASIS CTF Finals 2018/crypto/Ariogen/README.md`
- Commit: `d9f8d0114ebdbc43f7b8eb2a367d39aad396faba`
- URL: https://github.com/VoidHack/write-ups/blob/d9f8d0114ebdbc43f7b8eb2a367d39aad396faba/ASIS%20CTF%20Finals%202018/crypto/Ariogen/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
