# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - randcrack-Fed DSA k Prediction (CSAW CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-518A0FC7C2A035E8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#randcrack-fed-dsa-k-prediction-csaw-ctf-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

DSA signing uses random.randrange() to pick k. If the server also exposes a "forgot password" endpoint that leaks Python random outputs, feed 624 × 32-bit samples to randcrack, predict the next k, and solve x = (s*k - h) * r^-1 mod q for the private key.

## Concept

Apply the documented randcrack-Fed DSA k Prediction (CSAW CTF 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented randcrack-Fed DSA k Prediction (CSAW CTF 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- DSA signing uses random.randrange() to pick k. If the server also exposes a "forgot password" endpoint that leaks Python random outputs, feed 624 × 32-bit samples to randcrack, pre
- randcrack-Fed DSA k Prediction (CSAW CTF 2018)

## Tools

python

## Phases

### analysis: Recognize randcrack-Fed DSA k Prediction (CSAW CTF 2018)

DSA signing uses random.randrange() to pick k. If the server also exposes a "forgot password" endpoint that leaks Python random outputs, feed 624 × 32-bit samples to randcrack, predict the next k, and solve x = (s*k - h) * r^-1 mod q for the private key.

### exploitation: randcrack-Fed DSA k Prediction (CSAW CTF 2018)

Apply the documented randcrack-fed dsa k prediction (csaw ctf 2018) technique with challenge-specific parameters and inspect the result.

```python
from randcrack import RandCrack
rc = RandCrack()
for _ in range(624 // 2):
    v = getrand64()
    rc.submit(v & 0xffffffff); rc.submit(v >> 32)
k = rc.predict_randrange(2, q)
x = ((s*k - h) * pow(r, -1, q)) % q
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#randcrack-fed-dsa-k-prediction-csaw-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
