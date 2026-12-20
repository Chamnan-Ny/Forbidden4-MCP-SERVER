# CTF Crypto - RSA Attacks - Polynomial Hash with Trivial Root (Pragyan 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6A38F1C42742879E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/rsa-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#small-public-exponent-cube-root
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Half of d leaked (MSB or LSB). Write partial_d = known + 2^t·x where |x|<2^{t} small, and enumerate k<e from e·d ≡ 1+k·φ(N). For each k, build univariate f_k(x)= known+2^t·x - (1+k·(N+1))/e + k·(p+q)/e → small root x modulo e reveals missing bits. Lattice ≈35×35 solves 1056/1060 bits leaked from 2048-bit d (≈ 11 of 2048 bits unknown per block) in seconds. For e=65537 (common), FNP (Feng-Nitta-Phan) refinement saves ≈17 bits over naive bound.

## Concept

Half of d leaked (MSB or LSB). Write partial_d = known + 2^t·x where |x|<2^{t} small, and enumerate k<e from e·d ≡ 1+k·φ(N). For each k, build univariate f_k(x)= known+2^t·x - (1+k·(N+1))/e + k·(p+q)/e → small root x modulo e reveals missing bits. Lattice ≈35×35 solves 1056/1060 bits leaked from 2048-bit d (≈ 11 of 2048 bits unknown per block) in seconds. For e=65537 (common), FNP (Feng-Nitta-Phan) refinement saves ≈17 bits over naive bound.

## Objective

Apply the documented Stereotyped Coppersmith Attack (Single Modulus, Known Prefix) — Stereotyped Coppersmith technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Small e (typically 3) with small message. When m^e < n, the ciphertext is just m^e without modular reduction — take the integer eth root.
- Small Public Exponent (Cube Root)
- Same message encrypted with same n but two different public exponents e1, e2 where gcd(e1, e2) = 1. Recover plaintext without factoring n.
- Common Modulus Attack
- Private exponent d is small (d < N^0.25). The continued fraction expansion of e/n reveals d.
- Wiener's Attack (Small Private Exponent)
- Wiener's bound d < N^0.25 is tight for continued fractions. Boneh-Durfee pushes to d < N^0.292 via a bivariate Coppersmith lattice. Same condition e·d ≡ 1 (mod φ(N)) with φ(N)=N+1-
- Boneh-Durfee Attack (Small Private Exponent beyond Wiener, d < N^0.292)
- Half of d leaked (MSB or LSB). Write partial_d = known + 2^t·x where |x|<2^{t} small, and enumerate k<e from e·d ≡ 1+k·φ(N). For each k, build univariate f_k(x)= known+2^t·x - (1+k
- Partial Key Exposure: Known Bits of d (MSB/LSB via Coppersmith)
- One prime factor p has a smooth p-1 (all prime factors of p-1 are small). Compute a^(B!) mod n; GCD with n reveals p.
- Pollard's p-1 Factorization
- Pollard's p-1 fails when p-1 has a large prime factor but p+1 is smooth. Williams p+1 uses Lucas sequences V_n(P,1) in Z_n — smooth p+1 then divides V_{M}-2 where M=lcm(1..B). ECM
- Williams p+1 Factorization and ECM Chain
- Same plaintext m encrypted with e different public keys (all with exponent e, typically e=3). Use CRT to reconstruct m^e, then take the eth root.
- Hastad's Broadcast Attack
- Extension of Hastad's broadcast attack when each recipient applies a known linear transform c_i = (a_i * m + b_i)^e mod n_i before encryption.
- Hastad Broadcast Attack with Linear Padding -- Coppersmith (PlaidCTF 2017)
- Single n (e=3), plaintext m = K + x where K known prefix (e.g., b'squ1rrel{' or b'<REDACTED_FLAG>') and x small unknown suffix. Unlike Hastad's *multi-modulus* broadcast, this is *
- Stereotyped Coppersmith Attack (Single Modulus, Known Prefix) — Stereotyped Coppersmith
- CRT exponents dp = d mod (p-1) and dq = d mod (q-1) are unusually small (dp,dq < N^0.073 for e≈N). Then e·dp = 1 + k1·(p-1) and e·dq = 1 + k2·(q-1) with k1,k2 < e·N^{-0.073} small,
- Small-CRT Attack: dp, dq < N^0.073 — Small CRT dp,dq (small CRT dp)
- Challenges invent non-standard φ*(n) and use it as phi for d = e^{-1} mod φ*. Two distinct cases, and only the second one is an attack:
- Custom Totient Checklist: phi=(p^4-1)(q^4-1) and Variant Totients
- Server decrypts RSA PKCS#1 v1.5 and leaks whether the plaintext starts with 0x00 0x02 (or any distinguishable behavior: error code, timing, content length). Adaptive chosen-ciphert
- Bleichenbacher Decryption Oracle (0x00 0x02) — PKCS#1 v1.5 Interval Attack
- (Loopy Primes): q = next_prime(p), making p ~ q ~ sqrt(N). Also known as Fermat factorization — works whenever |p - q| is small.
- RSA with Consecutive Primes (Fermat Factorization)
- (six-seven): RSA primes p, q composed only of digits {6, 7}, ending in 7.
- RSA with Restricted-Digit Primes (LACTF 2026)
- (six-seven-again): p = base + 10^k * x where base is fully known and x is small (x < N^0.25).
- Coppersmith for Structured RSA Primes (LACTF 2026)
- Flask app implements RSA-OAEP with custom hash (PBKDF2, 2M iterations). Python's short-circuit or evaluation creates a timing oracle: if the first byte Y != 0, PBKDF2 is never call
- Manger's Attack on RSA-OAEP via Timing Oracle (HTB Early Bird)
- (!!Cand1esaNdCrypt0!!): RSA signature scheme using polynomial hash g(x,a,b) = x(x^2 + ax + b) mod P.
- Polynomial Hash with Trivial Root (Pragyan 2026)

## Tools

python, gmpy2, pycryptodome, sympy, git, sage, fpylll

## Phases

### analysis: Recognize Polynomial Hash with Trivial Root (Pragyan 2026)

(!!Cand1esaNdCrypt0!!): RSA signature scheme using polynomial hash g(x,a,b) = x(x^2 + ax + b) mod P.

### exploitation: Polynomial Hash with Trivial Root (Pragyan 2026)

Apply the documented polynomial hash with trivial root (pragyan 2026) technique with challenge-specific parameters and inspect the result.

```python
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF61  # 128-bit prime
# Compute required suffix value mod P
req = (-prefix_val * pow(256, suffix_len, P)) % P
# Brute-force partial bytes until all printable ASCII
while True:
    high = os.urandom(32).translate(printable_table)
    low_val = (req - int.from_bytes(high, 'big') * shift) % P
    low = low_val.to_bytes(16, 'big')
    if all(32 <= b <= 126 for b in low):
        suffix = high + low
        break
# Signature is simply 0
```

## Failed Approaches / Negative Results

- If m^e > n (message padded or large), the modular reduction destroys the simple root. In that case, try Hastad's broadcast attack or Coppersmith's short-pad attack.

## Lessons Learned

- If m^e > n (message padded or large), the modular reduction destroys the simple root. In that case, try Hastad's broadcast attack or Coppersmith's short-pad attack.

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/rsa-attacks.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#small-public-exponent-cube-root
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#common-modulus-attack
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#wieners-attack-small-private-exponent
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#boneh-durfee-attack-small-private-exponent-beyond-wiener-d-n0292
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#partial-key-exposure-known-bits-of-d-msblsb-via-coppersmith
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#pollards-p-1-factorization
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#williams-p1-factorization-and-ecm-chain
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#hastads-broadcast-attack
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#hastad-broadcast-attack-with-linear-padding----coppersmith-plaidctf-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#stereotyped-coppersmith-attack-single-modulus-known-prefix-stereotyped-coppersmith
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#small-crt-attack-dp-dq-n0073-small-crt-dpdq-small-crt-dp
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#custom-totient-checklist-phip4-1q4-1-and-variant-totients
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#bleichenbacher-decryption-oracle-0x00-0x02-pkcs1-v15-interval-attack
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#rsa-with-consecutive-primes-fermat-factorization
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#rsa-with-restricted-digit-primes-lactf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#coppersmith-for-structured-rsa-primes-lactf-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#mangers-attack-on-rsa-oaep-via-timing-oracle-htb-early-bird
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-crypto/rsa-attacks.md#polynomial-hash-with-trivial-root-pragyan-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
