# CTF Crypto - Exotic Algebraic Structures (Part 2) - Differential Privacy Laplace Noise Cancellation (Pwn2Win 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51A2E1934928C28D`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/exotic-crypto-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#differential-privacy-laplace-noise-cancellation-pwn2win-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server implements differential privacy by adding Laplace noise (mean 0, scale λ) to character ordinals before returning them. Since Laplace noise has zero mean, querying the same position many times and averaging the results cancels the noise via the Law of Large Numbers.

## Concept

Apply the documented Differential Privacy Laplace Noise Cancellation (Pwn2Win 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Differential Privacy Laplace Noise Cancellation (Pwn2Win 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server implements differential privacy by adding Laplace noise (mean 0, scale λ) to character ordinals before returning them. Since Laplace noise has zero mean, querying the same p
- Differential Privacy Laplace Noise Cancellation (Pwn2Win 2017)

## Tools

python

## Phases

### analysis: Recognize Differential Privacy Laplace Noise Cancellation (Pwn2Win 2017)

Server implements differential privacy by adding Laplace noise (mean 0, scale λ) to character ordinals before returning them. Since Laplace noise has zero mean, querying the same position many times and averaging the results cancels the noise via the Law of Large Numbers.

### exploitation: Differential Privacy Laplace Noise Cancellation (Pwn2Win 2017)

Apply the documented differential privacy laplace noise cancellation (pwn2win 2017) technique with challenge-specific parameters and inspect the result.

```python
import requests
import statistics

def recover_char(position, num_queries=1000):
    """Average 1000 noisy responses to cancel Laplace noise."""
    samples = []
    for _ in range(num_queries):
        noisy_val = query_server(position)
        samples.append(noisy_val)
    # Mean converges to true value as queries → ∞
    true_val = round(statistics.mean(samples))
    return chr(true_val)

flag = ''.join(recover_char(i) for i in range(flag_length))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/exotic-crypto-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/exotic-crypto-2.md#differential-privacy-laplace-noise-cancellation-pwn2win-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
