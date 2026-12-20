# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - Mersenne Twister Seed Recovery from Subset Sum (Tokyo Westerns 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47269A931DC785E2`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#mersenne-twister-seed-recovery-from-subset-sum-tokyo-westerns-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

MT19937 seeded with a 32-bit value generates subset-sum problems (e.g., "which elements from this set sum to target?"). Solving small subset-sum problems leaks specific MT output values. Two recovered outputs at indices 0 and 227 are sufficient to invert the MT seeding process.

## Concept

Apply the documented Mersenne Twister Seed Recovery from Subset Sum (Tokyo Westerns 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Mersenne Twister Seed Recovery from Subset Sum (Tokyo Westerns 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- MT19937 seeded with a 32-bit value generates subset-sum problems (e.g., "which elements from this set sum to target?"). Solving small subset-sum problems leaks specific MT output v
- Mersenne Twister Seed Recovery from Subset Sum (Tokyo Westerns 2017)

## Tools

python

## Phases

### analysis: Recognize Mersenne Twister Seed Recovery from Subset Sum (Tokyo Westerns 2017)

MT19937 seeded with a 32-bit value generates subset-sum problems (e.g., "which elements from this set sum to target?"). Solving small subset-sum problems leaks specific MT output values. Two recovered outputs at indices 0 and 227 are sufficient to invert the MT seeding process.

### exploitation: Mersenne Twister Seed Recovery from Subset Sum (Tokyo Westerns 2017)

Apply the documented mersenne twister seed recovery from subset sum (tokyo westerns 2017) technique with challenge-specific parameters and inspect the result.

**Expected:** mt[i] = mt[i-624] XOR twist(mt[i-624], mt[i-623])

### analysis: Mersenne Twister Seed Recovery from Subset Sum (Tokyo Westerns 2017) (implementation 2)

Apply the documented mersenne twister seed recovery from subset sum (tokyo westerns 2017) technique with challenge-specific parameters and inspect the result.

```python
import random

def crack_seed_from_two_outputs(mt0_val, mt227_val):
    """Try all 2^32 seeds until MT outputs match recovered values."""
    for seed in range(2**32):
        r = random.Random()
        r.seed(seed)
        # Generate enough to reach indices 0 and 227
        outputs = [r.getrandbits(32) for _ in range(228)]
        if outputs[0] == mt0_val and outputs[227] == mt227_val:
            return seed
    return None

# After recovering seed, all future (and past) outputs are predictable
r = random.Random()
r.seed(recovered_seed)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#mersenne-twister-seed-recovery-from-subset-sum-tokyo-westerns-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
