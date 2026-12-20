# Difficult Decryption

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E680A02567FDE182`
> Repository: apoirrier/CTFs-writeups
> Original path: TJCTF2020/Cryptography/DifficultDecryption.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Cryptography/DifficultDecryption.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TJCTF 2020
**Difficulty:** 

## Description

We get an exchange between Alice and Bob. We can see the encoded message using a one time pad, the shared key being obtained using a Diffie-Hellman key exchange. As a remainder, the exchange works as follow: A common modulus p and a generator g are chosen. Here p is the modulus and g the base. Alice and Bob choose private keys A and B. They send to each other their public keys pA = g^A [p] and pB = g^B [p] They deduce the same shared key K = pA ^ B = pB ^ A = g^(AB) [p]. Then this shared key is xored with the message to get the ciphertext.

## Concept

Reproduce the documented solution for Difficult Decryption and recover the flag.

## Objective

Reproduce the documented solution for Difficult Decryption and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 7/7 snippets parsed; none executed.

## Indicators

- Extended Euclid's Algorithm and Modular Inversion
- Very naïve factorization and phi computation
- Gauss Algorithm for the CRT
- Implementation of Pohlig–Hellman Algorithm

## Tools

python

## Phases

### analysis: Extended Euclid's Algorithm and Modular Inversion

(Source)

```python
def egcd(a, b):
    if a == 0:
        return (b, 0, 1)
    else:
        g, y, x = egcd(b % a, a)
        return (g, x - (b // a) * y, y)

def modinv(a, m):
    g, x, y = egcd(a, m)
    if g != 1:
        raise Exception('modular inverse does not exist')
    else:
        return x % m
```

### analysis: Very naïve factorization and phi computation

Perform the documented Very naïve factorization and phi computation step.

```python
def compute_phi(N):
    N_ = N
    phi = 1
    x = 2
    while N_ != 1:
        if N_ % x == 0:
            N_ //= x
            phi *= (x-1)
            while N_ % x == 0:
                N_ //= x
                phi *= x
        x += 1
    return phi

def factorize(N):
    N_ = N
    factors = []
    exponents = []
    x = 2
    while N_ != 1:
        if N_ % x == 0:
            N_ //= x
            factors.append(x)
            exponents.append(1)
            while N_ % x == 0:
                N_ //= x
                exponents[-1] += 1
        x += 1
    return factors, exponents
```

### analysis: Gauss Algorithm for the CRT

(Source)

```python
def ChineseRemainderGauss(n, N, a):
    result = 0
    for i in range(len(n)):
        ai = a[i]
        ni = n[i]
        bi = N // ni
        result += ai * bi * modinv(bi, ni)
    return result % N
```

### analysis: Implementation of Pohlig–Hellman Algorithm

Then comes the real interesting part: the implementation of Pohlig–Hellman Algorithm. First I define a naïve brute force for solving the DLP: This function bruteforces the solution of the DLP A^x = B [p], knowing the order of A is at most q. Using this function, I can compute a DLP solution modulo q^m where q is prime. The following function finds x modulo q^m such that alpha^x = beta [p]. To do this, I express x = a_0 + a_1 q + ... + a_{b-1} q^(b-1) [q^m], and I compute coefficients a_i one by

```python
def bruteforce_DLP(A, B, p, q):
    for i in range(q):
        if B == pow(A,i,p):
            return i
```

### analysis: Implementation of Pohlig–Hellman Algorithm (command 2)

Then comes the real interesting part: the implementation of Pohlig–Hellman Algorithm. First I define a naïve brute force for solving the DLP: This function bruteforces the solution of the DLP A^x = B [p], knowing the order of A is at most q. Using this function, I can compute a DLP solution modulo q^m where q is prime. The following function finds x modulo q^m such that alpha^x = beta [p]. To do this, I express x = a_0 + a_1 q + ... + a_{b-1} q^(b-1) [q^m], and I compute coefficients a_i one by

```python
def easy_DLP(q, m, alpha, beta, p):
    A = pow(alpha, order//q, p)
    alpha1 = modinv(alpha,p)

    q_pow = 1
    x = 0
    for i in range(m):
        B = pow(beta, order // (q_pow*q), p)
        ai = bruteforce_DLP(A, B, p, q)
        x += (ai*q_pow)
        beta *= pow(alpha1, ai*q_pow, N)
        beta = beta % N
        q_pow *= q
    return x
```

### analysis: Implementation of Pohlig–Hellman Algorithm (command 3)

Then comes the real interesting part: the implementation of Pohlig–Hellman Algorithm. First I define a naïve brute force for solving the DLP: This function bruteforces the solution of the DLP A^x = B [p], knowing the order of A is at most q. Using this function, I can compute a DLP solution modulo q^m where q is prime. The following function finds x modulo q^m such that alpha^x = beta [p]. To do this, I express x = a_0 + a_1 q + ... + a_{b-1} q^(b-1) [q^m], and I compute coefficients a_i one by

```python
def pohlig_hellman(alpha, beta, p, order):
    remainders = []
    modulo = []
    factors, exponents = factorize(order)
    for q,m in zip(factors,exponents):
        remainders.append(easy_DLP(q, m, alpha, beta, p))
        modulo.append(q**m)

    return ChineseRemainderGauss(modulo, order, remainders)
```

### flag_recovery: Finding the flag

With all our number theory algorithms, we can find the flag. Flag:

```python
# Define constants
N = 491988559103692092263984889813697016406
g = 5
yA = 232042342203461569340683568996607232345
yB = 76405255723702450233149901853450417505

ctxt = 12259991521844666821961395299843462461536060465691388049371797540470

# Find the subgroup generated by g
phi = compute_phi(N)
factors_phi, _ = factorize(phi)

order = phi
for p in factors_phi:
    while pow(g, order // p, N) == 1:
        order //= p
print("Order:", order)
# Order: 39329404631756038800

# Solve the DLP
xA = pohlig_hellman(g, yA, N, order)
print("Alice's secret key:", xA)
# Alice's secret key: 25222735067058727456

# Compute the shared key and decrypt the OTP
key = pow(yB, xA, N)
print(bytes.fromhex(hex(ctxt ^ key)[2:]))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TJCTF2020/Cryptography/DifficultDecryption.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TJCTF2020/Cryptography/DifficultDecryption.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
