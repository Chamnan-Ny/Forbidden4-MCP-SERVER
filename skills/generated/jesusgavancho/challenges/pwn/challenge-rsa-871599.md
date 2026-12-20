---
id: challenge-rsa-871599
name: rsa
description: Reference: https://medium.com/@gowtham180502/implementing-rsa-algorithm-using-python-836f7da2a8e0
category: pwn
triggers: [rsa, general, unknown]
tools: [python, openssl, pycryptodome]
artifacts: [.pem]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-05f2bba9d1c3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# rsa

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-05f2bba9d1c3.json` (`TECH-554427B09BB879A1`)
**Source validation:** `imported`

## When to use

- rsa
- general
- Unknown

## Steps

### 1. RSA Algorithm in Python

Reference: https://medium.com/@gowtham180502/implementing-rsa-algorithm-using-python-836f7da2a8e0

```python
from Crypto.Util.number import getPrime, long_to_bytes
from math import gcd # for greatest common divisor

class RSA:
	def __init__(self):
		# p, q (large prime numbers)
		self.p = getPrime(512)
		self.q = getPrime(512)

		# calculate n (n is used for both the public key (n, e) and the private key (n, d))
		self.n = self.p * self.q

		# calculate t (totient, or called as 'phi')
		self.t = (self.p - 1) * (self.q - 1)

		# calculate e (e is one of the puclic key (n, e))
		for i in range(2, self.t):
			if gcd(i, self.t) == 1:
            self.e = i
            break

		# calculate d (d is one of the private key(e, d))
		self.d = pow(self.e, -1, self.t)

	def encrypt(self, plaintext: str):
		# ciphertext = plaintext ** e % n
		ct = pow(int(plaintext.encode().hex(), 16), self.e, self.n)
		return long_to_bytes(ct)

	def decrypt(self, ciphertext: str):
		# plaintext = ciphertext ** d % n
		pt = pow(int(ciphertext.hex()), self.d, self.n)
		return long_to_bytes(pt)

	def sign(self, plaintext: str):
		h = SHA256.new()
		h.update(plaintext.encode())
		# signed_plaintext = hash(plaintext) ** d % n
		signed_pt = pow(bytes_to_long(h.digest()), self.d, self.n)
		return signed_pt

msg = "Hello"

rsa = RSA()
enc_msg = rsa.encrypt(msg)
dec_msg = rsa.decrypt(enc_msg)
```

### 2. n

p and q should be prime numbers.

```python
n = p * q
```

### 3. e (Exponentiation)

65536 is often used for the value of exponentiation (e).

```python
e = 65537
```

### 4. Factoring `n` into two prime numbers (`p`, `q`)

Reference: https://cryptohack.org/courses/public-key/rsa_factoring/ We can calculate prime numbers (p and q) by factoring n (n = p * q). To do that, we can use online tools such as factordb, or create a Python script as below.

```python
from sympy import factorint

n = 510143758735509025530880200653196460532653147

factors = factorint(n)
print(f"factors: {factors}")
# factors: {25889363174021185185929: 1, 19704762736204164635843: 1}
```

### 5. Phi is `n - 1` if `n` is prime

If n is prime, totient (phi) will be n - 1.

```python
t = n - 1
```

### 6. Calculate Totient from Many Factors

If there are many factors of n, we can multiply each (factor - 1) to calculate totient.

```python
factors = [factor1, factor2, factor3, factor4]

t = 1
for factor in factors:
    t *= (factor-1)

print(f"totient: {t}")
```

### 7. Generate a Keypair

To generate a private key, To generate a public key,

```bash
# genrsa: Generate an RSA private key
openssl genrsa -out private-key.pem 2048
```

### 8. Generate a Keypair (command 2)

To generate a private key, To generate a public key,

```bash
openssl rsa -in private-key.pem -pubout -out public-key.pem
```

## Placeholders to review

`SHA256`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
