# RSA Pop Quiz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E85A7E18145A198E`
> Repository: apoirrier/CTFs-writeups
> Original path: CSAWQual2021/crypto/RSAPopQuiz.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/CSAWQual2021/crypto/RSAPopQuiz.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CSAWQual 2021
**Difficulty:** 

## Description

Part 1 --> This is one of the most common RSA attacks in CTFs! We are given N, e, c. What strikes me the most is the size of e: while usually it is small to speed up encoding, in this instance it was huge. With a quick Google search, I found out about Wiener's attack. Also found this implementation by orisano to solve the challenge: And we get the plaintext: Wiener wiener chicken dinner.

## Concept

Reproduce the documented solution for RSA Pop Quiz and recover the flag.

## Objective

Reproduce the documented solution for RSA Pop Quiz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/5 snippets parsed; none executed.

## Indicators

- Part 1: Wiener attack
- Part 2: Sexy primes
- Part 3: LSB oracle
- Part 4: Half of private key leaked

## Tools

netcat, python, pwntools, gmpy2, pycryptodome

## Phases

### exploitation: Part 1: Wiener attack

Part 1 --> This is one of the most common RSA attacks in CTFs! We are given N, e, c. What strikes me the most is the size of e: while usually it is small to speed up encoding, in this instance it was huge. With a quick Google search, I found out about Wiener's attack. Also found this implementation by orisano to solve the challenge: And we get the plaintext: Wiener wiener chicken dinner.

```python
import owiener
from Crypto.Util.number import *
def decrypt(N,e,c):
    d = owiener.attack(e, N)
    ptxt = pow(c, d, N)
    return long_to_bytes(ptxt)
```

### analysis: Part 2: Sexy primes

Part 2 --> Sexy primes were used to make the modulus! We are given N, e, c with standard e = 65537. Once again, a quick Google search tells us that sexy primes are prime numbers that differ from each other by 6. Thus N = pq = (x-3)(x+3) = q^2 -9 with x = (p+q) / 2. So it suffices to compute the square root of N+9 to factor N. The plaintext: Who came up with this math term anyway?

```python
from gmpy2 import isqrt
from Crypto.Util.number import *
def decrypt(N,e,c):
    x = isqrt(N+9)
    p = x+3
    q = x-3

    phi = (p-1)*(q-1)
    d = inverse(e, phi)
    ptxt = pow(c, d, N)
    return long_to_bytes(ptxt)
```

### analysis: Part 3: LSB oracle

Part 3 --> Looks like there is a oracle which is telling the LSB of the plaintext. That will not help you, right? For this part we are given an oracle, which for a ciphertext c' provided, decrypts it and gives us the parity of the underlying plaintext. Once again, a quick Google search gives us an explanation on how to perform an LSB oracle attack. The idea is to exploit the malleability of RSA: given a plaintext P whose ciphertext is C = P^e [p], if we multiply C by 2^e we obtain C' = (2P)^e [p

```python
from pwn import *
from Crypto.Util.number import *
def call_oracle(i):
    sh.recvuntil("What would you like to decrypt? (please respond with an integer)")
    s = (c * pow(1  1:
        s = call_oracle(iteration)
        if s == 0:
            max_ptxt = (min_ptxt + max_ptxt) // 2
        else:
            min_ptxt = (min_ptxt + max_ptxt) // 2
        iteration += 1
    
    p0 = call_oracle(0)
    
    return long_to_bytes(2*(min_ptxt // 2) + p0)
```

**Expected:** gives us the parity of the underlying plaintext.

### analysis: Part 4: Half of private key leaked

Part 4 --> Oops, looks like I leaked part of the private key. Hope that doesn't come back to bite me! We are given N,e,c, but also half of the bits of the private key d. This required more Google search on my part. I first found a paper from Boneh, Durfee, Frankel which allow to recover the whole private key with only 25% of it, by exploiting Coppersmith's method to find solutions for bivariate polynomials. This is quite complicated, and I instead used a method described by Upadhyay in section 4

```python
N = 53523840361634555386194280963037354859483052562632729769165675810505598288013743042261840228298328281117879194597931960331719813761349813439550320528957840853984882253591831299878826803732528820422024748635462285368477452443396385303789037849508296814149293490161268537717655238974601920328385850302145454603
e = 17
d0 = 7565211940302382757085839466022161502998205311979170860907363348501269960122056381413986075660980761708192565492543107573368278661828038009955653300334001
c = 16813454958619968329958450653219356153512497465481768932041821961901559219589723277365056005689134407783857864615764587035713860590569018998855924124639772933950875371098369482578820981648440616650740497497005156926851684229847492876569920477309654627525605446844507567016586790084728047537951205924718387751
d0bits = 512
nBits = 1024
```

**Expected:** show that |d - d'| <= 3*sqrt(N).

### analysis: Part 4: Half of private key leaked (command 2)

Part 4 --> Oops, looks like I leaked part of the private key. Hope that doesn't come back to bite me! We are given N,e,c, but also half of the bits of the private key d. This required more Google search on my part. I first found a paper from Boneh, Durfee, Frankel which allow to recover the whole private key with only 25% of it, by exploiting Coppersmith's method to find solutions for bivariate polynomials. This is quite complicated, and I instead used a method described by Upadhyay in section 4

```python
def find_d(N,e,c,d0,d0bits=512):
    for k in range(1,e):
        # Approximate d using N instead of phi
        d = ((k * N + 1) // e)

        # Replace the LSB of d by the known value
        d ^= (d % (1 << d0bits))
        d ^= d0

        # Brute force the remaining 4 bits
        for i1 in range(2):
            for i2 in range(2):
                for i3 in range(2):
                    for i4 in range(2):
                        d ^= (i1 << 512)
                        d ^= (i2 << 513)
                        d ^= (i3 << 514)
                        d ^= (i4 << 515)

                        if pow(pow(2,e,N),d,N) == 2:
                            return d
```

**Expected:** show that |d - d'| <= 3*sqrt(N).

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `CSAWQual2021/crypto/RSAPopQuiz.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/CSAWQual2021/crypto/RSAPopQuiz.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
