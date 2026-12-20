# rsa

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-66176141C4BD4E81`
> Repository: p4-team/ctf
> Original path: 2016-03-12-0ctf/rsa/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/rsa/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2016 03 12 0 CTF
**Difficulty:** 

## Description

ENG PL We get a ciphertext that seems to be encrypted via RSA from openssl commandline. We also have access to the public key, and therefore we proceed like with standard RSA cipher, by recovering parameters: e = 3 n = 23292710978670380403641273270002884747060006568046290011918413375473934024039715180540887338067 And using YAFU we factor the modulus into: p = 26440615366395242196516853423447 q = 27038194053540661979045656526063 r = 32581479300404876772405716877547 We get 3 prime numbers. This is still fine, this could simply be multiprime RSA. There is nothing fancy about it, the totient is simply (p-1)(q-1)(r-1) and rest of the calculation goes as usual. But it doesn't, because we find that

## Concept

ENG PL We get a ciphertext that seems to be encrypted via RSA from openssl commandline. We also have access to the public key, and therefore we proceed like with standard RSA cipher, by recovering parameters: e = 3 n = 23292710978670380403641273270002884747060006568046290011918413375473934024039715180540887338067 And using YAFU we factor the modulus into: p = 26440615366395242196516853423447 q = 27038194053540661979045656526063 r = 32581479300404876772405716877547 We get 3 prime numbers. This is still fine, this could simply be multiprime RSA. There is nothing fancy about it, the totient is simply (p-1)(q-1)(r-1) and rest of the calculation goes as usual. But it doesn't, because we find that

## Objective

Reproduce the documented solution for rsa and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- RSA? (Crypto, 2p)
- RSA? (Crypto, 2p) (command 2)
- RSA? (Crypto, 2p) (command 3)

## Tools

python, openssl, radare2

## Phases

### analysis: RSA? (Crypto, 2p)

ENG PL We get a ciphertext that seems to be encrypted via RSA from openssl commandline. We also have access to the public key, and therefore we proceed like with standard RSA cipher, by recovering parameters: e = 3 n = 23292710978670380403641273270002884747060006568046290011918413375473934024039715180540887338067 And using YAFU we factor the modulus into: p = 26440615366395242196516853423447 q = 27038194053540661979045656526063 r = 32581479300404876772405716877547 We get 3 prime numbers. This is

```python
roots0 = [5686385026105901867473638678946, 7379361747422713811654086477766, 13374868592866626517389128266735]
roots1 = [19616973567618515464515107624812]
roots2 = [6149264605288583791069539134541, 13028011585706956936052628027629, 13404203109409336045283549715377]
```

### analysis: RSA? (Crypto, 2p) (command 2)

ENG PL We get a ciphertext that seems to be encrypted via RSA from openssl commandline. We also have access to the public key, and therefore we proceed like with standard RSA cipher, by recovering parameters: e = 3 n = 23292710978670380403641273270002884747060006568046290011918413375473934024039715180540887338067 And using YAFU we factor the modulus into: p = 26440615366395242196516853423447 q = 27038194053540661979045656526063 r = 32581479300404876772405716877547 We get 3 prime numbers. This is

```python
def extended_gcd(aa, bb):
    lastremainder, remainder = abs(aa), abs(bb)
    x, lastx, y, lasty = 0, 1, 1, 0
    while remainder:
        lastremainder, (quotient, remainder) = remainder, divmod(lastremainder, remainder)
        x, lastx = lastx - quotient * x, x
        y, lasty = lasty - quotient * y, y
    return lastremainder, lastx * (-1 if aa < 0 else 1), lasty * (-1 if bb < 0 else 1)

def modinv(a, m):
    g, x, y = extended_gcd(a, m)
    if g != 1:
        raise ValueError
    return x % m

def gauss(c0, c1, c2, n0, n1, n2):
    N = n0 * n1 * n2
    N0 = N / n0
    N1 = N / n1
    N2 = N / n2
    d0 = modinv(N0, n0)
    d1 = modinv(N1, n1)
    d2 = modinv(N2, n2)
    return (c0*N0*d0 + c1*N1*d1 + c2*N2*d2) % N

roots0 = [5686385026105901867473638678946, 7379361747422713811654086477766, 13374868592866626517389128266735]
roots1 = [19616973567618515464515107624812]
roots2 = [6149264605288583791069539134541, 13028011585706956936052628027629, 13404203109409336045283549715377]

for r0 in roots0:
    for r1 in roots1:
        for r2 in roots2:
            M = gauss(r0, r1, r2, p, q, r)
            print long_to_bytes(M)
```

### analysis: RSA? (Crypto, 2p) (command 3)

ENG PL We get a ciphertext that seems to be encrypted via RSA from openssl commandline. We also have access to the public key, and therefore we proceed like with standard RSA cipher, by recovering parameters: e = 3 n = 23292710978670380403641273270002884747060006568046290011918413375473934024039715180540887338067 And using YAFU we factor the modulus into: p = 26440615366395242196516853423447 q = 27038194053540661979045656526063 r = 32581479300404876772405716877547 We get 3 prime numbers. This is

```python
roots0 = [5686385026105901867473638678946, 7379361747422713811654086477766, 13374868592866626517389128266735]
roots1 = [19616973567618515464515107624812]
roots2 = [6149264605288583791069539134541, 13028011585706956936052628027629, 13404203109409336045283549715377]
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-12-0ctf/rsa/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-12-0ctf/rsa/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
