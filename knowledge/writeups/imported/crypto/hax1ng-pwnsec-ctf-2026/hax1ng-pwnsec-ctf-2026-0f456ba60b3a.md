# Gap Gap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-18BF0A8DE2264F08`
> Repository: hax1ng/pwnsec-ctf-2026
> Original path: crypto/gap-gap/README.md
> Source: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/gap-gap/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

There are two gaps in this RSA key. One gap is in the private exponent. The other is hiding between a shared divisor and the modulus. @chamaaaa We're given chall.py (the RSA key generator) and a live service that prints a fresh N, e, c, and a partially redacted private exponent d_leak each connection.

## Concept

Reproduce the documented solution for Gap Gap and recover the flag.

## Objective

Reproduce the documented solution for Gap Gap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/5 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Concept
- Exploitation
- Exploitation (command 2)

## Tools

python, sage

## Phases

### analysis: Initial Analysis

This looks like RSA, but the key generation is doing something very unusual. Instead of two independent random primes, it builds both primes out of a shared 600-bit prime g: The service also hands us the private exponent d with a hole punched in it. The full d is 124 decimal digits; we get the first 47 and the last 47, with the middle 30 digits replaced by *: So the "two gaps" from the flavor text are literal: 1. a 30-digit gap in the private exponent, and 2. a hidden shared divisor g sitting be

```python
g = getPrime(600)
p = 2 * g * a + 1          # so p - 1 = 2*g*a
q = 2 * g * b + 1          # so q - 1 = 2*g*b
h = p * b + a
lam = 2 * g * a * b        # Carmichael lambda, since gcd(a,b)=1
e = pow(d, -1, lam)
```

**Expected:** d_leak = '93561958556505568031598881410780016108913853954' + '*'*30 + '61501251584271136576288777262606558999703562879'

### analysis: The Vulnerability / Core Concept

Two algebraic facts fall out of the generator, and together they break it. Fact 1 — 2*g divides e*d - 1. Because d is the private exponent, e*d - 1 = k * lambda = k * (2*g*a*b) for some integer k. So e*d - 1 is a multiple of 2*g, and in particular of the unknown 600-bit prime g. Fact 2 — 2*g divides N - 1 too. Expand the modulus: So the same hidden g divides both the private-exponent relation and N - 1. That's the "gap between a shared divisor and the modulus." Now the leaked digits turn this in

**Expected:** N - 1 = (2*g*a + 1)(2*g*b + 1) - 1
      = 2*g*(2*g*a*b + a + b)
      = 2*g*h           (since h = p*b + a = 2*g*a*b + a + b)
...
d(x) = prefix*10^77 + suffix + 10^47 * x = d0 + B*x,   B = 10^47
...
M = (N-1)/2 = g*h
f(x) = (e*d0 - 1)/2 + (e*B/2)*x   (mod M)

### exploitation: Exploitation

Full solver: solve.sage (SageMath, for the lattice step) with verify.py as a fast pure-Python cross-check. Step 1 — Recover the 30 missing digits with Coppersmith. This is the one heavy (lattice) step: Step 2 — Pull out the shared divisor with a GCD. Both relations share 2*g: Step 3 — Factor N from the N-1 = 2*g*h structure. We have h = (N-1)/(2*g), and since h = lambda + (a+b) with a+b tiny (~425 bits) compared to h (~1447 bits), k is simply the nearest integer to e*d/h: verify.py does the same

```python
B = 10^47
d0 = prefix * 10^77 + suffix
M = (N - 1) // 2
R. = PolynomialRing(Zmod(M))
f = (e * d0 - 1) // 2 + (e * B // 2) * x
f = f * inverse_mod(Integer(f.leading_coefficient()), M)   # make it monic
roots = f.small_roots(X=10^30, beta=0.292, epsilon=0.02)
middle = Integer(roots[0])        # -> 394763461651477606961253008639
d = Integer(d0 + B * middle)      # full 124-digit private exponent
```

**Expected:** output.

### exploitation: Exploitation (command 2)

Full solver: solve.sage (SageMath, for the lattice step) with verify.py as a fast pure-Python cross-check. Step 1 — Recover the 30 missing digits with Coppersmith. This is the one heavy (lattice) step: Step 2 — Pull out the shared divisor with a GCD. Both relations share 2*g: Step 3 — Factor N from the N-1 = 2*g*h structure. We have h = (N-1)/(2*g), and since h = lambda + (a+b) with a+b tiny (~425 bits) compared to h (~1447 bits), k is simply the nearest integer to e*d/h: verify.py does the same

```python
g = gcd(e*d - 1, N - 1) // 2
assert g.nbits() == 600 and is_prime(g)
```

**Expected:** output.

### exploitation: Exploitation (command 3)

Full solver: solve.sage (SageMath, for the lattice step) with verify.py as a fast pure-Python cross-check. Step 1 — Recover the 30 missing digits with Coppersmith. This is the one heavy (lattice) step: Step 2 — Pull out the shared divisor with a GCD. Both relations share 2*g: Step 3 — Factor N from the N-1 = 2*g*h structure. We have h = (N-1)/(2*g), and since h = lambda + (a+b) with a+b tiny (~425 bits) compared to h (~1447 bits), k is simply the nearest integer to e*d/h: verify.py does the same

```python
h = (N - 1) // (2*g)
k = Integer(round(QQ(e*d) / h))
lam = (e*d - 1) // k
s  = h - lam          # = a + b
ab = lam // (2*g)     # = a * b
Delta = s^2 - 4*ab
sqrt_Delta = Integer(Delta).isqrt()
a = (s + sqrt_Delta) // 2
b = (s - sqrt_Delta) // 2
p, q = 2*g*a + 1, 2*g*b + 1
```

**Expected:** output.

### flag_recovery: Flag

Quick reproduction (no Sage needed — uses the digits Coppersmith already found):

Documented artifact:

### flag_recovery: Flag (command 2)

Quick reproduction (no Sage needed — uses the digits Coppersmith already found):

```bash
python3 verify.py
plaintext = b''
```

## Lessons Learned

- Structured RSA primes (p = 2*g*a + 1) leak algebraic relations. Here the same hidden g divides both e*d - 1 and N - 1.
- A partially known secret becomes a Coppersmith small-root over an unknown divisor problem when the correct value vanishes modulo a large unknown factor.
- Check that a polynomial's leading coefficient is invertible before making it monic — dividing out a common factor of 2 was the small but essential preprocessing step.
- Generator size constraints can turn an approximate relation into an exact one: a + b < 2*g lets a plain divmod recover the factors.
- In instance-based CTFs, a mathematically valid plaintext from the *static attachment* can still differ from the *live* accepted flag. Always solve the fresh capture.

## Source

- Repository: `hax1ng/pwnsec-ctf-2026`
- Path: `crypto/gap-gap/README.md`
- Commit: `e318d219c0b701ff6bdc9200d79ac90f264a12c7`
- URL: https://github.com/hax1ng/pwnsec-ctf-2026/blob/e318d219c0b701ff6bdc9200d79ac90f264a12c7/crypto/gap-gap/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
