# Heavy Computation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5322F28AED7E140C`
> Repository: apoirrier/CTFs-writeups
> Original path: SharkyCTF2020/Crypto/HeavyComputation.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Crypto/HeavyComputation.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** SharkyCTF 2020
**Difficulty:** 

## Description

We are given a Python script And the flag.enc file produced by this script. Well actually by an equivalent script. As the description says, deriving the key using this function will be impossible as it is linear in NB_ITERATIONS, which is greater than 10^28... We also see that the key derivation comes from only a 2 bytes password, so we may brute force it offline if we can rewrite the KDF efficiently.

## Concept

Reproduce the documented solution for Heavy Computation and recover the flag.

## Objective

Reproduce the documented solution for Heavy Computation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/7 snippets parsed; none executed.

## Indicators

- First loop
- First loop (command 2)
- First loop (command 3)
- Second loop

## Tools

python, file, pycryptodome

## Phases

### analysis: First loop

This simplifies easily to start = pow(password, e NB_ITERATIONS, N). However, e NB_ITERATIONS is still too big an exponent. From number theory, we know we can compute this efficiently by simplifying the exponent mod phi(N) (where phi is Euler's totient function). We then need to compute phi. The creator of the challenge fucked up, and therefore factorizing N is very very hard... Until around the middle of the competition, they published a message saying to consider the big factor of N as a prime

```python
start = bytes_to_long(password)
for i in range(NB_ITERATIONS):
    start = start ** e
    start %= N
```

### analysis: First loop (command 2)

This simplifies easily to start = pow(password, e NB_ITERATIONS, N). However, e NB_ITERATIONS is still too big an exponent. From number theory, we know we can compute this efficiently by simplifying the exponent mod phi(N) (where phi is Euler's totient function). We then need to compute phi. The creator of the challenge fucked up, and therefore factorizing N is very very hard... Until around the middle of the competition, they published a message saying to consider the big factor of N as a prime

```python
start = pow(password, pow(e, NB_ITERATIONS, phi), N)
```

### analysis: First loop (command 3)

This simplifies easily to start = pow(password, e NB_ITERATIONS, N). However, e NB_ITERATIONS is still too big an exponent. From number theory, we know we can compute this efficiently by simplifying the exponent mod phi(N) (where phi is Euler's totient function). We then need to compute phi. The creator of the challenge fucked up, and therefore factorizing N is very very hard... Until around the middle of the competition, they published a message saying to consider the big factor of N as a prime

```python
NB_ITERATIONS = 10871177237854734092489348927
e = 65538
N = 16725961734830292192130856503318846470372809633859943564170796604233648911148664645199314305393113642834320744397102098813353759076302959550707448148205851497665038807780166936471173111197092391395808381534728287101705

phi = 4 * 22 * 60 * 700 * (N // (5*23*61*701) - 1)
```

### analysis: Second loop

Let's again use number theory to simplify the computation. We have: As x^a x^b = x^(a+b), we can factorize the computation big_exponent is the sum of a geometric progression, so we can simplify it once more: Once again, we may want to compute it mod phi, so first we invert e-1 mod phi and then we compute big_exponent. For the inversion, I quickly coded my version of extended Euclid algorithm, but I'm sure some library provides modinv.

```python
key = 1
for i in range(NB_ITERATIONS):
    key = key ** e
    key %= N
    key *= start
    key %= N
```

### analysis: Second loop (command 2)

Let's again use number theory to simplify the computation. We have: As x^a x^b = x^(a+b), we can factorize the computation big_exponent is the sum of a geometric progression, so we can simplify it once more: Once again, we may want to compute it mod phi, so first we invert e-1 mod phi and then we compute big_exponent. For the inversion, I quickly coded my version of extended Euclid algorithm, but I'm sure some library provides modinv.

```python
key = pow(start, e ** (NB_ITERATIONS-1), N) * pow(start, e ** (NB_ITERATIONS-2), N) * ... * pow(start, e ** 0, N) % N
```

### analysis: Second loop (command 3)

Let's again use number theory to simplify the computation. We have: As x^a x^b = x^(a+b), we can factorize the computation big_exponent is the sum of a geometric progression, so we can simplify it once more: Once again, we may want to compute it mod phi, so first we invert e-1 mod phi and then we compute big_exponent. For the inversion, I quickly coded my version of extended Euclid algorithm, but I'm sure some library provides modinv.

```python
big_exponent = sum([e ** i for i in range(NB_ITERATIONS)])
key = pow(start, big_exponent, N)
```

### exploitation: Final attack

Once we have a fast key derivation, we can execute the brute force attack. The full script is here: The key is ~@. Flag:

```python
from Crypto.Util.number import bytes_to_long, long_to_bytes, GCD, isPrime
from Crypto.Cipher import AES
from hashlib import sha256

import sys
sys.setrecursionlimit(6400)

def egcd(a,b):
    # Returns (g,u,v) such that au+bv = g = gcd(a,b)
    if b == 0:
        return (a, 1, 0)
    g,u,v = egcd(b, a%b)
    return (g,v,u-(a//b)*v)

def modinv(a,n):
    g,u,_ = egcd(a,n)
    return u % n

NB_ITERATIONS = 10871177237854734092489348927
e = 65538
N = 16725961734830292192130856503318846470372809633859943564170796604233648911148664645199314305393113642834320744397102098813353759076302959550707448148205851497665038807780166936471173111197092391395808381534728287101705

phi = 4 * 22 * 60 * 700 * (N // (5*23*61*701) - 1)

def derive_key(password):
	start = bytes_to_long(password)
	
	expo = pow(e, NB_ITERATIONS, phi)
	start = pow(start, expo, N)

	expo2 = (expo - 1) % phi
	d = modinv(e-1, phi)
	expo2 = (expo2*d) % phi

	key = pow(start, expo2, N)
	
	return sha256(long_to_bytes(key)).digest()

for i in range(256*256):
	password = 
	try:
		if not password.decode().isprintable():
			continue
	except:
		continue

	key = derive_key(password)
	IV = b"random_and_safe!"
	cipher = AES.new(key, AES.MODE_CBC,IV)

	with open("flag.enc", "rb") as in_file:
		dec = cipher.decrypt(in_file.read())
		try:
			print(dec.decode())
		except:
			continue
	print(password)
	print(key)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `SharkyCTF2020/Crypto/HeavyComputation.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/SharkyCTF2020/Crypto/HeavyComputation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
