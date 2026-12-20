# popcnt oracle — BlackHat MEA Quals 2026 (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-367258055EF567A8`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: crypto/popcnt_oracle/README.md
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/crypto/popcnt_oracle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Textbook RSA-2048. We are handed e, n, c = m^e mod n for a uniformly random secret m, and then an unlimited number of queries. Each query x returns i.e. the Hamming weight of the RSA *decryption* of x. Send x == m and you get the flag. So this is a partial-information decryption oracle. Everything hinges on how much a single integer in [0, 2048] tells us about a 2048-bit secret.

## Concept

Textbook RSA-2048. We are handed e, n, c = m^e mod n for a uniformly random secret m, and then an unlimited number of queries. Each query x returns i.e. the Hamming weight of the RSA *decryption* of x. Send x == m and you get the flag. So this is a partial-information decryption oracle. Everything hinges on how much a single integer in [0, 2048] tells us about a 2048-bit secret.

## Objective

Reproduce the documented solution for popcnt oracle — BlackHat MEA Quals 2026 (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The challenge
- 2.1 The oracle is a full decryption oracle in disguise
- 2.2 Doubling is where the leak lives
- 2.2 Doubling is where the leak lives (command 2)

## Tools

netcat, python, file, pycryptodome

## Phases

### analysis: 1. The challenge

Textbook RSA-2048. We are handed e, n, c = m^e mod n for a uniformly random secret m, and then an unlimited number of queries. Each query x returns i.e. the Hamming weight of the RSA *decryption* of x. Send x == m and you get the flag. So this is a partial-information decryption oracle. Everything hinges on how much a single integer in [0, 2048] tells us about a 2048-bit secret.

```python
import os
from Crypto.Util.number import getPrime
from math import gcd
import secrets

flag = os.environ.get("DYN_FLAG", "<REDACTED_FLAG>")

e = 65537
while True:
    p = getPrime(1024)
    q = getPrime(1024)
    if gcd((p-1)*(q-1), e) == 1:
        break
n = p * q
d = pow(e, -1, (p-1)*(q-1))
m = secrets.randbelow(n)
c = pow(m, e, n)

print(f"{e = }")
print(f"{n = }")
print(f"{c = }")
while True:
    x = int(input("x> "))
    if x == m:
        print(flag)
        break
    print(pow(x, d, n).bit_count())
```

**Expected:** popcount(x^d mod n)

### exploitation: 2.1 The oracle is a full decryption oracle in disguise

RSA is multiplicatively homomorphic. For any s we choose: So the service will happily tell us popcount(m·s mod n) for any s we like. That is the entire attack surface — we cannot add, only multiply, so we can only ever probe the *orbit* { m·s mod n }. (Sanity check: the trivial query x = c returns popcount(m) itself, since c^d = m. One number, not much use on its own.)

Documented artifact:
x = c · s^e  (mod n)      ⟹      x^d = (m^e · s^e)^d = m · s   (mod n)

**Expected:** returns popcount(m) itself, since c^d = m.

### analysis: 2.2 Doubling is where the leak lives

Take s = 2^k and define Because n is odd and V_k < n, the sequence obeys That r_k is exactly the classic RSA half/parity oracle bit. And it is not just *a* bit — the whole sequence *is* the number: Proof: r_k = ⌊2·V_k / n⌋ and V_{k+1} = 2·V_k − r_k·n. Unrolling gives m/n = Σ_{k≥0} r_k · 2^−(k+1), the standard binary expansion of the real number m/n. Since n < 2^2048, knowing r_0 … r_2048 pins m/n to an interval of width 2^−2049, i.e. pins m to an interval of width n/2^2049 < 1 — a unique integer

Documented artifact:
V_k = m · 2^k  mod n

### analysis: 2.2 Doubling is where the leak lives (command 2)

Take s = 2^k and define Because n is odd and V_k = n     ... call this bit r_k = 1

### analysis: 2.2 Doubling is where the leak lives (command 3)

Take s = 2^k and define Because n is odd and V_k < n, the sequence obeys That r_k is exactly the classic RSA half/parity oracle bit. And it is not just *a* bit — the whole sequence *is* the number: Proof: r_k = ⌊2·V_k / n⌋ and V_{k+1} = 2·V_k − r_k·n. Unrolling gives m/n = Σ_{k≥0} r_k · 2^−(k+1), the standard binary expansion of the real number m/n. Since n < 2^2048, knowing r_0 … r_2048 pins m/n to an interval of width 2^−2049, i.e. pins m to an interval of width n/2^2049 < 1 — a unique integer

Documented artifact:
m/n = 0.r_0 r_1 r_2 r_3 …     (binary)

### analysis: 2.3 The observation that makes it work

Doubling an integer never changes its popcount — it is just a left shift. Therefore: So query the chain x_k = c · (2^k)^e mod n for k = 0, 1, 2, …, read off P_k = popcount(V_k), and compare neighbours: You can see this immediately in the raw output — the equal-popcount runs are obvious: One query per bit. ~2050 queries and we are done… except for one problem.

Documented artifact:
r_k = 0   ⟹   popcount(V_{k+1}) = popcount(V_k)      ALWAYS, exactly

**Expected:** output — the equal-popcount runs are obvious: One query per bit.

### analysis: 2.3 The observation that makes it work (command 2)

Doubling an integer never changes its popcount — it is just a left shift. Therefore: So query the chain x_k = c · (2^k)^e mod n for k = 0, 1, 2, …, read off P_k = popcount(V_k), and compare neighbours: You can see this immediately in the raw output — the equal-popcount runs are obvious: One query per bit. ~2050 queries and we are done… except for one problem.

Documented artifact:
P_{k+1} ≠ P_k   ⟹   r_k = 1     (certain — a reduction definitely happened)
P_{k+1} = P_k   ⟹   r_k = 0     (probably)

**Expected:** output — the equal-popcount runs are obvious: One query per bit.

### analysis: 2.3 The observation that makes it work (command 3)

Doubling an integer never changes its popcount — it is just a left shift. Therefore: So query the chain x_k = c · (2^k)^e mod n for k = 0, 1, 2, …, read off P_k = popcount(V_k), and compare neighbours: You can see this immediately in the raw output — the equal-popcount runs are obvious: One query per bit. ~2050 queries and we are done… except for one problem.

Documented artifact:
1005, 1005, 1005, 991, 990, 1061, 1061, 1046, 1046, 1046, 1025, 1056, 1055, 1055, 1055, ...
        ^^^^^^^^^^ r=0,0        ^^^^ r=0       ^^^^^^^^^^ r=0,0

**Expected:** output — the equal-popcount runs are obvious: One query per bit.

### analysis: 3. The problem: the oracle lies ~1.25% of the time

The implication above only runs one way. When a reduction *does* happen, V_{k+1} = 2V_k − n, whose popcount is essentially an independent sample — but it can coincidentally equal popcount(V_k), and then we silently record a 1 as a 0. How often? The popcount of a random 2048-bit value is Binomial(2048, ½): Two independent such variables collide with probability Roughly half of the ~2049 bits are 1s, so we expect ~13 silently corrupted bits per run. Measured across six local trials: 12, 17, 11, 17

Documented artifact:
mean  μ = 1024
sd    σ = √2048 / 2 ≈ 22.6

**Expected:** C(1024, 13) ≈ 2^90

### analysis: 3. The problem: the oracle lies ~1.25% of the time (command 2)

The implication above only runs one way. When a reduction *does* happen, V_{k+1} = 2V_k − n, whose popcount is essentially an independent sample — but it can coincidentally equal popcount(V_k), and then we silently record a 1 as a 0. How often? The popcount of a random 2048-bit value is Binomial(2048, ½): Two independent such variables collide with probability Roughly half of the ~2049 bits are 1s, so we expect ~13 silently corrupted bits per run. Measured across six local trials: 12, 17, 11, 17

Documented artifact:
P(collision) = Σ_j P(X=j)² ≈ 1 / (2σ√π) ≈ 1 / 80 ≈ 1.25%

**Expected:** C(1024, 13) ≈ 2^90

### analysis: 4. The fix: a second chain + beam search

Redundancy has to come from a different chain. Query a second multiplier t = 3: By the same argument, that chain measures the binary expansion of frac(3·θ), where θ = m/n. The two chains are *not* independent unknowns — they are the same secret. Multiplication by 3 in binary mixes bits through carries, so any hypothesis about a prefix of θ predicts a prefix of frac(3θ), which we can check against chain 3's measurements. Crucially: Because a measured 1 is certain, predicting a 0 where chain 3 mea

Documented artifact:
x = c · (3 · 2^k)^e  mod n      ⟹      3·m·2^k  mod n

### analysis: 4.2 Making the prediction cheap

The neat implementation trick. Naively you would compute 3m mod n for the interval endpoints and divide by n to extract expansion bits — big divisions at every level of every state. But working directly with θ's expansion, everything becomes pure L-bit integer arithmetic with no division at all: Z0 ^ Z1 finds the first bit where the interval's endpoints disagree; everything above it is determined. Each state tracks how many bits it has already verified per chain, so only the ~1 newly pinned bit

```python
# theta ∈ [Xp, Xp+1) / 2^Lp   ->   frac(t*theta) ∈ [Z0, Z1] / 2^Lp
Y0, Y1 = t * Xp, t * (Xp + 1) - 1
if (Y0 >> Lp) != (Y1 >> Lp):
    continue                            # interval straddles a multiple of n: no prediction yet
Z0, Z1 = Y0 & mask, Y1 & mask
i = Lp - (Z0 ^ Z1).bit_length()         # how many leading bits are pinned down
```

## Lessons Learned

- "Only a popcount" is not a small leak.
- Multiplicative homomorphism turns any oracle on x^d mod n into an oracle on the entire orbit m·s mod n, and popcount(2v) = popcount(v) is an exact* identity — that is all it takes to stream out the binary expansion of m/n, one bit per query.
- The 1.25% collision rate looks fatal (2^90 corrections) until you notice a measured 1 is never wrong.
- That turns cross-checks into hard contradictions and lets a beam search prune deterministically instead of statistically.
- When a noisy channel has no repeat, change the question.
- You cannot re-measure r_k, but you can measure a *different* linear view of the same secret (frac(3θ)) and force the two to agree.

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `crypto/popcnt_oracle/README.md`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/crypto/popcnt_oracle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
