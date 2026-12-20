# BBBB Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7EB77181D5C9C96F`
> Repository: pcw109550/write-up
> Original path: 2023/Dice/BBBB/README.md
> Source: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2023/Dice/BBBB/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2023
**Difficulty:** 

## Description

i prefer LCGs over QCGs to be honest... based off BBB from SECCON CTF 2022 bbbb.py

## Concept

Below is the problem logic. Step 1: Key Generation The challenge first initializes lcg as the form $<REDACTED_FLAG> = f(X_{n}) = a X_{n} + b \mod p$, where $X$ is the sequence of random values and $p$ is $1024$ bit prime. $b$ and $p$ are given, and we have power to control $a$. Let $k$ in range(5). Five RSA public key pairs $N_{k}, e_{k}$ are generated. Public modulus $N_{k}$ is $2048$ bits. Each $e_{k}$ is generated using the lcg, asking the attacker to input seed $X_{0}$ for lcg. lcg state advances t = randint(10, 100) times, and the final output $X_{t}$ will be the public exponent $e_{k}$ for RSA) each. Denote each seed as $s_{k}$. Generated $e_{k}$ must be greater than $10$. Step 2: Encryption

## Objective

Reproduce the documented solution for BBBB Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Control seed and $a$ to fix $e = 11$
- Coppersmith Attack
- Coppersmith Attack (command 2)

## Tools

python, file, sage

## Phases

### analysis: Control seed and $a$ to fix $e = 11$

Becaue all public modulus $n_{k}$ differs, it seems that the only way to get flag is using Hastad's Broadcast Attack. To apply this, we must make all public keys share the same public exponent $e$, and $e$ must be small. The smallest value we can use is $e = 11$. We can control $a$ and seed $s_{k}$ to make the final rng state be $e = 11$ by high probability. Let $X_{i}, <REDACTED_FLAG>, <REDACTED_FLAG>, <REDACTED_FLAG>, <REDACTED_FLAG>$ be consecutive lcg states for some non-negative integer $i$. If we meticulously cho

```python
def gen_cycle(p, b):
    e = 11
    R. = PolynomialRing(Zmod(p), "x")

    eq = x**5 - 1
    roots = eq.roots()
    for root, _ in roots:
        if root == 1:
            continue
        a = root
        seeds = [e]
        for i in range(4):
            seeds.append(rng(a, seeds[-1], b, p))
        if len(set(seeds)) != len(seeds):
            continue
        assert rng(a, seeds[-1], b, p) == seeds[0]
        return a, seeds

    assert False
```

### exploitation: Coppersmith Attack

We supply $a$ and seeds $s_{k}$ to fix $e_{k}$ as $e = 11$, each with probability as 20%. We have five public keys, so in order to fix every key, the expected trials to set all public exponents as $e = 11$ will be $5 ^ 5 = 3125$. This is too much. We need to calculate the minimum number $T$ of $(n_{k}, e_{k}, r_{k}, c_{k})$ pairs. Each pair gives at most $2048 ( 1 / e - \epsilon)$ information to find hidden bits, by applying Coppersmith attack. $e$ will be the degree of monic polynomial: $x ^ e

```python
def hastad(ns, rs, cs):
    e = 11
    # do not know the exact length of flag
    for L in reversed(range(30, 44)):
        pwn.log.info(f"{L = }")

        X_len = 8 * (L + 4)
        NUM = len(ns)
        assert NUM == 3
        C = bytes_to_long(b"dice{")  = PolynomialRing(Zmod(prod(ns)))
        ts = [crt([int(i == j) for j in range(NUM)], ns) for i in range(NUM)]
        gs = [
            (ts[i] * ((x * (1 << (16 * 8)) + rs[i] + C) ** e - cs[i]))
            for i in range(NUM)
        ]
        g = sum(gs)
        g = g.monic()
        beta = e * 8 * (L + 4) / (2048 * NUM)
        epsilon = 1 / 32
        pwn.log.info(f"beta = {float(beta)}")
        pwn.log.info(f"epsilon = {float(epsilon)}")

        set_verbose(2)
        roots = g.small_roots(X=2**X_len, beta=beta, epsilon=epsilon)
        set_verbose(0)
        for root in roots:
            flag_cand = Integer(root)
            FLAG_cand = long_to_bytes(flag_cand)[:-4]
            return FLAG_cand
```

### exploitation: Coppersmith Attack (command 2)

We supply $a$ and seeds $s_{k}$ to fix $e_{k}$ as $e = 11$, each with probability as 20%. We have five public keys, so in order to fix every key, the expected trials to set all public exponents as $e = 11$ will be $5 ^ 5 = 3125$. This is too much. We need to calculate the minimum number $T$ of $(n_{k}, e_{k}, r_{k}, c_{k})$ pairs. Each pair gives at most $2048 ( 1 / e - \epsilon)$ information to find hidden bits, by applying Coppersmith attack. $e$ will be the degree of monic polynomial: $x ^ e

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `pcw109550/write-up`
- Path: `2023/Dice/BBBB/README.md`
- Commit: `a0f35e8a326e930238e72df933284fc14513e9e6`
- URL: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2023/Dice/BBBB/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
