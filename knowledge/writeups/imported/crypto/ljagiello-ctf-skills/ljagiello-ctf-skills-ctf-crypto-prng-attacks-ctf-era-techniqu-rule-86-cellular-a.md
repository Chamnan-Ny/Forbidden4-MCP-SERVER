# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - Rule 86 Cellular Automaton PRNG Reversal via Z3 (Insomni'hack 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E1403DF7947B736`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#rule-86-cellular-automaton-prng-reversal-via-z3-insomnihack-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Wolfram elementary cellular automaton Rule 86 used as PRNG. Reverse through 128 rounds using Z3 Bool arrays:

## Concept

Apply the documented Rule 86 Cellular Automaton PRNG Reversal via Z3 (Insomni'hack 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented Rule 86 Cellular Automaton PRNG Reversal via Z3 (Insomni'hack 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Wolfram elementary cellular automaton Rule 86 used as PRNG. Reverse through 128 rounds using Z3 Bool arrays:
- Rule 86 Cellular Automaton PRNG Reversal via Z3 (Insomni'hack 2018)

## Tools

python, z3

## Phases

### analysis: Recognize Rule 86 Cellular Automaton PRNG Reversal via Z3 (Insomni'hack 2018)

Wolfram elementary cellular automaton Rule 86 used as PRNG. Reverse through 128 rounds using Z3 Bool arrays:

### exploitation: Rule 86 Cellular Automaton PRNG Reversal via Z3 (Insomni'hack 2018)

Apply the documented rule 86 cellular automaton prng reversal via z3 (insomni'hack 2018) technique with challenge-specific parameters and inspect the result.

```python
from z3 import *

def RULE86(x, y, z):
    return Or(And(Not(x), Not(y), z), And(Not(x), y, Not(z)),
              And(x, Not(y), Not(z)), And(x, y, Not(z)))

s = Solver()
state = [Bool(f'b{i}') for i in range(256)]
# Forward-compute 128 rounds symbolically
for round in range(128):
    new_state = [RULE86(state[(i-1)%256], state[i], state[(i+1)%256]) for i in range(256)]
    state = new_state
# Constrain final state to known output
for i, bit in enumerate(known_output):
    s.add(state[i] == (bit == 1))
s.check()
model = s.model()
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#rule-86-cellular-automaton-prng-reversal-via-z3-insomnihack-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
