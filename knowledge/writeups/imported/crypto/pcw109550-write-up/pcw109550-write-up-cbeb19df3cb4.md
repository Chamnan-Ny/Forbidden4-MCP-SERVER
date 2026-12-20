# IS THIS LCG? Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A474CEB12A057743`
> Repository: pcw109550/write-up
> Original path: 2022/RCTF/IS_THIS_LCG/README.md
> Source: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/RCTF/IS_THIS_LCG/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2022
**Difficulty:** 

## Description

Lets inspect task/task.py. We must crack textbook multiprime RSA having N = p1 * p2 * p3 * q. p1, p2, p3 are sourced by some weird linear congruential generator(LCG)-ish generators. We must recover p1, p2, p3 using output given.

## Concept

Lets inspect task/task.py. We must crack textbook multiprime RSA having N = p1 * p2 * p3 * q. p1, p2, p3 are sourced by some weird linear congruential generator(LCG)-ish generators. We must recover p1, p2, p3 using output given.

## Objective

Reproduce the documented solution for IS THIS LCG? Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Stage 1: `p1` from [`partial_challenge.py`](task/partial_challenge.py)
- Stage 2: `p2` from [`curve_challenge.py`](task/curve_challenge.py)
- Stage 2: `p2` from [`curve_challenge.py`](task/curve_challenge.py) (command 2)
- Stage 3: `p3` from [`matrix_challenge.py`](task/matrix_challenge.py)

## Tools

python, sage

## Phases

### analysis: Stage 1: `p1` from [`partial_challenge.py`](task/partial_challenge.py)

Truncated LCG's internal state can be recoverable using CVP. The attack is well known. Refer here and here for more details. Attack implemented in solve1() method.

```python
def gen_p1():
    m = 2 ** 1024
    a = bytes_to_long(b'Welcome to RCTF 2022')
    b = bytes_to_long(b'IS_THIS_LCG?')
    x = getRandomInteger(1024)
    for i in range(8):
        x = (a * x + b) % m
        print('x{} = {}'.format(i, hex(x >> 850)))
    x = (a * x + b) % m
    return next_prime(x)
```

### analysis: Stage 2: `p2` from [`curve_challenge.py`](task/curve_challenge.py)

This type of RNG is called EC-LCG. We have 7 x-coordinates of elliptic curve points. This part was the hardest part of this challenge. Guess the paper time! According to the paper: PREDICTING THE ELLIPTIC CURVE CONGRUENTIAL GENERATOR, The following theorem shows that if at least seven initial values are revealed, then it can be computed a curve E. Exactly matches our situation. Implement the paper! The determinant of the upper matrix T is a multiple of p2. So we recover p2 = gcd(T.determinant(),

```python
def gen_p2():
    p = getStrongPrime(1024)
    A = getRandomRange(p//2, p)
    B = getRandomRange(p//2, p)
    assert (4*A**3+27*B**2) % p != 0
    E = EllipticCurve(GF(p), [A, B])
    a = 1
    b = E.random_element()
    x = E.random_element()
    for i in range(7):
        x = a*x + b
        print('x{} = {}'.format(i, hex(x[0])))
    return p
```

**Expected:** shows that if at least seven initial values are revealed, then it can be computed a curve E.

### analysis: Stage 2: `p2` from [`curve_challenge.py`](task/curve_challenge.py) (command 2)

This type of RNG is called EC-LCG. We have 7 x-coordinates of elliptic curve points. This part was the hardest part of this challenge. Guess the paper time! According to the paper: PREDICTING THE ELLIPTIC CURVE CONGRUENTIAL GENERATOR, The following theorem shows that if at least seven initial values are revealed, then it can be computed a curve E. Exactly matches our situation. Implement the paper! The determinant of the upper matrix T is a multiple of p2. So we recover p2 = gcd(T.determinant(),

```python
T = matrix(
    ZZ,
    [
        [
            2 * X[i] ^ 2 + 2 * X[i] * (X[i - 1] + X[i + 1]),
            2 * X[i] - (X[i - 1] + X[i + 1]),
            2 * X[i],
            2,
            (X[i - 1] + X[i + 1]) * X[i] ^ 2,
        ]
        for i in range(1, 6)
    ],
)
```

**Expected:** shows that if at least seven initial values are revealed, then it can be computed a curve E.

### analysis: Stage 3: `p3` from [`matrix_challenge.py`](task/matrix_challenge.py)

We recover A and B by using simple matrix calculation. We optimize advancement of LCG state by 1337 1337 times by using the multiplicative order of A. We just need to advance LCG by pow(1337, 1337, Aorder), using the definition of order. We finally evaluate p3:

```python
def gen_p3():
    n, m = 8, next_prime(2^16)
    A, B, X = [random_matrix(Zmod(m), n, n) for _ in range(3)]
    for i in range(1337**1337):
        if i < 10:
            print('X{} = {}'.format(i, hex(mt2dec(X, n, m))))
        X = A*X + B
    return next_prime(mt2dec(X, n, m))
```

### analysis: Stage 3: `p3` from [`matrix_challenge.py`](task/matrix_challenge.py) (command 2)

We recover A and B by using simple matrix calculation. We optimize advancement of LCG state by 1337 1337 times by using the multiplicative order of A. We just need to advance LCG by pow(1337, 1337, Aorder), using the definition of order. We finally evaluate p3:

```python
X0 = dec2mt(X0, n, m)
X1 = dec2mt(X1, n, m)
X2 = dec2mt(X2, n, m)
delta1 = X1 - X0
delta2 = X2 - X1
A = delta2 * delta1 ^ (-1)
B = X1 - A * X0
```

### analysis: Stage 3: `p3` from [`matrix_challenge.py`](task/matrix_challenge.py) (command 3)

We recover A and B by using simple matrix calculation. We optimize advancement of LCG state by 1337 1337 times by using the multiplicative order of A. We just need to advance LCG by pow(1337, 1337, Aorder), using the definition of order. We finally evaluate p3:

```python
Aorder = A.multiplicative_order()
power = Integer(pow(1337, 1337, Aorder))
ApowN = A ^ power
I = matrix.identity(Zmod(m), n)
Fin = ApowN * X0 + (ApowN - I) * (A - I) ^ (-1) * B
p3 = next_prime(mt2dec(Fin, n, m))
```

### flag_recovery: Textbook RSA for flag

Textbook RSA time. We get flag: Full exploit code: solve.sage requiring inequality_cvp.sage: from rkm0959/Inequality_Solving_with_CVP. Problem source: task, output

```python
q = N // (p1 * p2 * p3)
phiN = (p1 - 1) * (p2 - 1) * (p3 - 1) * (q - 1)
e = 0x10001
d = pow(e, -1, phiN)
m = pow(c, d, N)

flag = long_to_bytes(int(m))
```

### flag_recovery: Textbook RSA for flag (command 2)

Textbook RSA time. We get flag: Full exploit code: solve.sage requiring inequality_cvp.sage: from rkm0959/Inequality_Solving_with_CVP. Problem source: task, output

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `pcw109550/write-up`
- Path: `2022/RCTF/IS_THIS_LCG/README.md`
- Commit: `a0f35e8a326e930238e72df933284fc14513e9e6`
- URL: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/RCTF/IS_THIS_LCG/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
