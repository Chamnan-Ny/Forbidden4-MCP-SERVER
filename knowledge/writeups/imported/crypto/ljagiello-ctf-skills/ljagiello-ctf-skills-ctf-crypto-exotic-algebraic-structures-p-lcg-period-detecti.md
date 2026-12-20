# CTF Crypto - Exotic Algebraic Structures (Part 2) - LCG Period Detection for Unlimited Output Prediction (X-MAS 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D303BBD3805D5AEB`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#lcg-period-detection-for-unlimited-output-prediction-x-mas-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server uses an LCG for RNG with a short period. Send repeated requests until you see a previously-observed output — you've found the period. From that point forward, every future value is known because the LCG cycles.

## Concept

Apply the documented LCG Period Detection for Unlimited Output Prediction (X-MAS 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented LCG Period Detection for Unlimited Output Prediction (X-MAS 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server uses an LCG for RNG with a short period. Send repeated requests until you see a previously-observed output — you've found the period. From that point forward, every future v
- LCG Period Detection for Unlimited Output Prediction (X-MAS 2018)

## Tools

python

## Phases

### analysis: Recognize LCG Period Detection for Unlimited Output Prediction (X-MAS 2018)

Server uses an LCG for RNG with a short period. Send repeated requests until you see a previously-observed output — you've found the period. From that point forward, every future value is known because the LCG cycles.

### exploitation: LCG Period Detection for Unlimited Output Prediction (X-MAS 2018)

Apply the documented lcg period detection for unlimited output prediction (x-mas 2018) technique with challenge-specific parameters and inspect the result.

```python
seen = {}
for i in itertools.count():
    v = fetch_next()
    if v in seen:
        period = i - seen[v]
        break
    seen[v] = i
# Now predict: future[i] == history[(i - period_start) % period]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#lcg-period-detection-for-unlimited-output-prediction-x-mas-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
