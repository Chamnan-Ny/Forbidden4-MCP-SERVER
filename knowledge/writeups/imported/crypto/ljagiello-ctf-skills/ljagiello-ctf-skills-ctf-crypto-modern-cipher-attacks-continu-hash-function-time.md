# CTF Crypto - Modern Cipher Attacks (Continued) - Hash Function Time Reversal via Cycle Detection (BSidesSF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B37A15B1A1637FA`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#hash-function-time-reversal-via-cycle-detection-bsidessf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF Skills
**Difficulty:** 

## Description

When a system uses iterated hashing as a "time" function (state_t = H(state_{t-1})), reverse time by exploiting the finite cycle structure:

## Concept

Apply the documented Hash Function Time Reversal via Cycle Detection (BSidesSF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Hash Function Time Reversal via Cycle Detection (BSidesSF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- When a system uses iterated hashing as a "time" function (state_t = H(state_{t-1})), reverse time by exploiting the finite cycle structure:
- Hash Function Time Reversal via Cycle Detection (BSidesSF 2025)

## Tools

python

## Phases

### analysis: Recognize Hash Function Time Reversal via Cycle Detection (BSidesSF 2025)

When a system uses iterated hashing as a "time" function (state_t = H(state_{t-1})), reverse time by exploiting the finite cycle structure:

### exploitation: Hash Function Time Reversal via Cycle Detection (BSidesSF 2025)

Apply the documented hash function time reversal via cycle detection (bsidessf 2025) technique with challenge-specific parameters and inspect the result.

```python
import hashlib

def hash_step(state):
    return hashlib.md5(state).digest()[:8]  # Truncated hash

def find_cycle(start):
    """Brent's cycle detection: returns (cycle_length, start_of_cycle)"""
    power = lam = 1
    tortoise = start
    hare = hash_step(start)
    while tortoise != hare:
        if power == lam:
            tortoise = hare
            power *= 2
            lam = 0
        hare = hash_step(hare)
        lam += 1
    # lam = cycle length; find cycle start
    tortoise = hare = start
    for _ in range(lam):
        hare = hash_step(hare)
    mu = 0
    while tortoise != hare:
        tortoise = hash_step(tortoise)
        hare = hash_step(hare)
        mu += 1
    return lam, mu  # cycle_length, cycle_start_offset

# Reverse from T_known to T_goal
cycle_len, _ = find_cycle(known_state)
forward_steps = (cycle_len - (t_known - t_goal)) % cycle_len
state = known_state
for _ in range(forward_steps):
    state = hash_step(state)
# state is now the value at t_goal
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#hash-function-time-reversal-via-cycle-detection-bsidessf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
