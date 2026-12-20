# The Clock - LACTF 2025 Crypto Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-52F21E810433AEF6`
> Repository: hax1ng/LACTF2026
> Original path: crypto/the_clock/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/crypto/the_clock/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

We're given a Python script implementing a Diffie-Hellman-style key exchange, but instead of using regular elliptic curves, it uses something called a "clock curve." Alice and Bob exchange public keys, compute a shared secret, and use it to encrypt the flag with AES. Our goal: break the crypto and recover the flag.

## Concept

Here's where it gets spicy. The clock curve group has an order (number of elements). For p ≡ 3 (mod 4), the order is exactly p + 1. Let's factor p + 1: Holy smooth number, Batman! Every single factor is tiny (under 65,000). This is a catastrophic weakness.

## Objective

Reproduce the documented solution for The Clock - LACTF 2025 Crypto Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- First Look at the Code
- First Look at the Code (command 2)
- Problem #1: Where's the Prime?
- Problem #1: Where's the Prime? (command 2)

## Tools

python, pycryptodome, sage

## Phases

### analysis: First Look at the Code

The challenge uses a curve defined by the equation: This is called a "clock curve" or "Pell conic" - it's basically a circle! Points on this circle form a group with the following addition law: If you squint at this, it looks suspiciously like the angle addition formulas from trig class. That's not a coincidence - we'll exploit this later.

Documented artifact:
x² + y² = 1 (mod p)

### analysis: First Look at the Code (command 2)

The challenge uses a curve defined by the equation: This is called a "clock curve" or "Pell conic" - it's basically a circle! Points on this circle form a group with the following addition law: If you squint at this, it looks suspiciously like the angle addition formulas from trig class. That's not a coincidence - we'll exploit this later.

```python
def clockadd(P1, P2):
    x1, y1 = P1
    x2, y2 = P2
    x3 = x1*y2 + y1*x2
    y3 = y1*y2 - x1*x2
    return x3, y3
```

### analysis: Problem #1: Where's the Prime?

Looking at line 5 of chall.py: Uh oh. The prime is missing! But we can recover it. Every point on the curve must satisfy x² + y² ≡ 1 (mod p). This means p divides (x² + y² - 1) for every point. We have three points (base, Alice's public key, Bob's public key), so we just compute the GCD: This gives us:

```python
p =
```

### analysis: Problem #1: Where's the Prime? (command 2)

Looking at line 5 of chall.py: Uh oh. The prime is missing! But we can recover it. Every point on the curve must satisfy x² + y² ≡ 1 (mod p). This means p divides (x² + y² - 1) for every point. We have three points (base, Alice's public key, Bob's public key), so we just compute the GCD: This gives us:

```python
p = gcd(x_base² + y_base² - 1, x_alice² + y_alice² - 1, x_bob² + y_bob² - 1)
```

### analysis: Problem #1: Where's the Prime? (command 3)

Looking at line 5 of chall.py: Uh oh. The prime is missing! But we can recover it. Every point on the curve must satisfy x² + y² ≡ 1 (mod p). This means p divides (x² + y² - 1) for every point. We have three points (base, Alice's public key, Bob's public key), so we just compute the GCD: This gives us:

Documented artifact:
p = 13767529254441196841515381394007440393432406281042568706344277693298736356611

### analysis: The Big Vulnerability

Here's where it gets spicy. The clock curve group has an order (number of elements). For p ≡ 3 (mod 4), the order is exactly p + 1. Let's factor p + 1: Holy smooth number, Batman! Every single factor is tiny (under 65,000). This is a catastrophic weakness.

Documented artifact:
p + 1 = 2² × 39623 × 41849 × 42773 × 46511 × 47951 × 50587 × 50741 × 51971 × 54983 × 55511 × 56377 × 58733 × 61843 × 63391 × 63839 × 64489

### analysis: The Math Trick

The clock curve has a beautiful property: it's isomorphic to the multiplicative group of a field extension. Specifically: Map each point (x, y) to the element y + ix in F_{p²} (where i² = -1) Clock addition becomes regular multiplication The discrete log becomes a standard problem that SageMath can solve instantly SageMath chews through this in about a second thanks to Pohlig-Hellman.

```python
# Map to F_{p²}
G = y_base + i * x_base  # Generator
A = y_alice + i * x_alice  # Alice's public key

# Solve: find alice_secret where G^alice_secret = A
alice_secret = discrete_log(A, G, p+1)
```

### flag_recovery: Getting the Flag

With Alice's secret key recovered, we compute the shared secret: Map it back to clock curve coordinates, hash with MD5 to get the AES key, and decrypt:

```python
shared = B^alice_secret  # Bob's public key raised to Alice's secret
```

### flag_recovery: Getting the Flag (command 2)

With Alice's secret key recovered, we compute the shared secret: Map it back to clock curve coordinates, hash with MD5 to get the AES key, and decrypt:

```python
key = md5(f"{shared_x},{shared_y}".encode()).digest()
flag = AES.decrypt(ciphertext, key)
```

### flag_recovery: Flag

("Time comes for you all" - fitting for a clock challenge!)

Documented artifact:
<REDACTED_FLAG>

## Lessons Learned

- Always check the group order - If it's smooth, Pohlig-Hellman destroys your security 2.
- Exotic curves aren't necessarily safer - The clock curve looks cool but has the same pitfalls as any other group-based crypto 3.
- Missing parameters can be recovered - The challenge tried to hide p, but the algebraic structure gave it away Fun challenge that combines algebra, number theory, and good old-fashioned CTF detective work!

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `crypto/the_clock/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/crypto/the_clock/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
