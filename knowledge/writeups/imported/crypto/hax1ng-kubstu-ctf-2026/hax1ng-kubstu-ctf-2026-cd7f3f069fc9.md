# capy256k1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F132D1AE63FD5D6`
> Repository: hax1ng/KubSTU-CTF-2026
> Original path: crypto/capy256k1/README.md
> Source: https://github.com/hax1ng/KubSTU-CTF-2026/blob/2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e/crypto/capy256k1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** KubSTU CTF 2026
**Difficulty:** 

## Description

A neighbouring lab shipped their own 256-bit, secp256k1-style curve — their own prime, their own "compact arithmetic," *"no needless checks, the points are all ours anyway."* A capybara skimmed the code and smirked: the class stores coordinates but never asks whether they actually lie on the curve. We get the source (capy256k1.py), one session's data (output.json) — a handful of diagnostic points, each with the result of a secret-key scalar multiply — and an encrypted flag. Recover the secret.

## Concept

Reproduce the documented solution for capy256k1 and recover the flag.

## Objective

Reproduce the documented solution for capy256k1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/4 snippets parsed; none executed.

## Indicators

- Initial Analysis
- The Vulnerability / Core Idea
- Exploitation
- Exploitation (command 2)

## Tools

python, sage

## Phases

### analysis: Initial Analysis

The advertised curve is y² = x³ + 7 over a 255-bit prime P. The Point class implements standard short-Weierstrass addition and a rmul scalar multiply. The flag is encrypted with a SHA-256 keystream derived from the 128-bit secret: The giveaway is right in the capybara's comment: Point.init just stores x, y and never verifies the curve equation. And look closely at the addition formulas — they use A (which is 0) but never use B. The curve constant b plays no role in point arithmetic at all.

```python
key = sha256(b"capy256k1:" + secret.to_bytes(32, "big")).digest()
# then XOR against sha256(key + counter) blocks
```

### analysis: The Vulnerability / Core Idea

This is a classic invalid-curve attack. Because the code never checks that a point is on y² = x³ + 7, and because the group law ignores b, any point (x, y) is implicitly treated as living on whatever curve y² = x³ + b' it happens to satisfy — and all arithmetic (including the secret scalar multiply) stays on *that* curve. Each diagnostic point defines its own b': For the four supplied probes these come out to b' = 2, 3, 4, 5. Those invalid curves have small, smooth orders — in this case small pr

```python
b' = y² - x³  (mod P)
```

**Expected:** 11799928573   90287601949   354690454903   11472381409

### exploitation: Exploitation

solve.sage loops over the diagnostics, rebuilds the real (invalid) curve for each, solves the small-subgroup DLP, and CRTs the residues: Recovered residues 3679953973, 26161617092, 223611984189, 8003312562 combine to: Deriving the keystream exactly as in capy256k1.py and XORing it against the ciphertext yields the flag. Because the order computations and discrete logs take over a minute, the solver was run on the kracken compute host with sage-run.

```python
point_b = field(item["y"])^2 - field(item["x"])^3     # recover b'
curve   = EllipticCurve(field, [0, point_b])
source  = curve(item["x"], item["y"])
response= curve(item["rx"], item["ry"])
order   = source.order()
residue = discrete_log(response, source, ord=order, operation="+")
```

**Expected:** secret = <REDACTED_SECRET>

### exploitation: Exploitation (command 2)

solve.sage loops over the diagnostics, rebuilds the real (invalid) curve for each, solves the small-subgroup DLP, and CRTs the residues: Recovered residues 3679953973, 26161617092, 223611984189, 8003312562 combine to: Deriving the keystream exactly as in capy256k1.py and XORing it against the ciphertext yields the flag. Because the order computations and discrete logs take over a minute, the solver was run on the kracken compute host with sage-run.

```python
secret = <REDACTED_SECRET>, orders))     # 128-bit secret via CRT
```

**Expected:** secret = <REDACTED_SECRET>

## Lessons Learned

- Invalid-curve attacks hinge on two things: no on-curve validation, and addition formulas that don't depend on b. This challenge had both.
- Points on invalid curves often land in small/smooth-order subgroups — solve the DLP there, then CRT the residues up to the full key.
- Always validate untrusted points lie on the intended curve before doing scalar multiplication (and the flavor text — "it looked straight in dev" — spells out the lesson).

## Source

- Repository: `hax1ng/KubSTU-CTF-2026`
- Path: `crypto/capy256k1/README.md`
- Commit: `2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e`
- URL: https://github.com/hax1ng/KubSTU-CTF-2026/blob/2cd2db8b1a27efb11d0e8d736ea0fe704d94c76e/crypto/capy256k1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
