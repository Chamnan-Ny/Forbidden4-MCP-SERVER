# Weiner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8677102CC7EAE4B8`
> Repository: hax1ng/kBxAc-CTF-2026
> Original path: crypto/weiner/README.md
> Source: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/crypto/weiner/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** KBxAc CTF 2026
**Difficulty:** 

## Description

Classic Wiener's attack on RSA. We're given n, e, c (chall.txt). The private exponent d was chosen far too small, so d appears among the continued-fraction convergents of e/n — recover it without factoring n the hard way, then decrypt. The title ("Weiner") and the hint ("small things") point straight at it.

## Concept

Reproduce the documented solution for Weiner and recover the flag.

## Objective

Reproduce the documented solution for Weiner and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- The Vulnerability / Core Concept
- Building the Exploit
- Running It

## Tools

python

## Phases

### analysis: The Vulnerability / Core Concept

RSA keys satisfy e·d ≡ 1 (mod φ(n)), i.e. e·d − 1 = k·φ(n) for some integer k, so: For a normal modulus φ(n) is close to n, so e/n ≈ k/d. Wiener's attack uses the fact that when d is unusually small, the fraction k/d shows up among the continued-fraction convergents of e/n. Continued fractions produce a short list of especially good rational approximations, so instead of guessing an enormous key we just test each convergent. For every convergent k/d: 1. Require (e·d − 1) % k == 0, giving a candi

**Expected:** e / φ(n) ≈ k / d

### exploitation: Building the Exploit

Pure-Python, no crypto library needed — see solve.py:

```python
def continued_fraction(a, b):
    while b:
        yield a // b
        a, b = b, a % b

# build convergents k/d from the CF terms of e/n; test each candidate d
for term in continued_fraction(e, n):
    k = term * num_one_back + num_two_back
    d = term * den_one_back + den_two_back
    ...
    if (e * d - 1) % k: continue
    phi = (e * d - 1) // k
    S = n - phi + 1
    disc = S*S - 4*n
    if disc < 0: continue
    r = isqrt(disc)
    if r*r != disc: continue
    p, q = (S + r)//2, (S - r)//2
    if p * q != n: continue
    m = pow(c, d, n)            # decrypt
    print(m.to_bytes((m.bit_length()+7)//8, "big").decode())
```

### analysis: Running It

That d looks gigantic to a human, but it's small *relative to the modulus* — which is exactly the condition Wiener's attack needs. In cryptography, size is always relative.

```bash
python3 solve.py
d = 2378116478248560756476009321494134642478824061833792867773378514405535037437
<REDACTED_FLAG>
```

## Lessons Learned

- RSA doesn't become secure just because the numbers look huge — the private exponent must also be generated safely. If d < n^0.25 (roughly), Wiener's attack recovers it almost instantly.
- Continued-fraction convergents turn "find a tiny d" into testing a short candidate list, bypassing factoring entirely.
- Verify each candidate by reconstructing p, q and checking p·q == n — this stops a random convergent from being mistaken for the answer.

## Source

- Repository: `hax1ng/kBxAc-CTF-2026`
- Path: `crypto/weiner/README.md`
- Commit: `264f7206f9b5b6270bed2cb8b0ce64cc647984f5`
- URL: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/crypto/weiner/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
