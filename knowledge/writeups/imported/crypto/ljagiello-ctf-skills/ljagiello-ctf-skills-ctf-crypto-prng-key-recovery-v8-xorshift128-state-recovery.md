# CTF Crypto - PRNG & Key Recovery - V8 XorShift128+ State Recovery (Math.random Prediction)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF5B0AF3A4D08BA3`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#v8-xorshift128-state-recovery-mathrandom-prediction
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Web challenge uses Math.floor(CONST * Math.random()) to generate tokens, codes, or game values. V8's Math.random() uses XorShift128+ (xs128p) PRNG. Given consecutive floored outputs, recover the internal state (state0, state1) with Z3, then predict future values.

## Concept

Apply the documented V8 XorShift128+ State Recovery (Math.random Prediction) technique when a challenge shows the same pattern.

## Objective

Apply the documented V8 XorShift128+ State Recovery (Math.random Prediction) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/3 snippets parsed; none executed.

## Indicators

- Web challenge uses Math.floor(CONST * Math.random()) to generate tokens, codes, or game values. V8's Math.random() uses XorShift128+ (xs128p) PRNG. Given consecutive floored output
- V8 XorShift128+ State Recovery (Math.random Prediction)

## Tools

python, z3

## Phases

### analysis: Recognize V8 XorShift128+ State Recovery (Math.random Prediction)

Web challenge uses Math.floor(CONST * Math.random()) to generate tokens, codes, or game values. V8's Math.random() uses XorShift128+ (xs128p) PRNG. Given consecutive floored outputs, recover the internal state (state0, state1) with Z3, then predict future values.

### exploitation: V8 XorShift128+ State Recovery (Math.random Prediction)

Apply the documented v8 xorshift128+ state recovery (math.random prediction) technique with challenge-specific parameters and inspect the result.

```python
def xs128p(state0, state1):
    s1 = state0 & 0xFFFFFFFFFFFFFFFF
    s0 = state1 & 0xFFFFFFFFFFFFFFFF
    s1 ^= (s1 > 17) & 0xFFFFFFFFFFFFFFFF
    s1 ^= s0 & 0xFFFFFFFFFFFFFFFF
    s1 ^= (s0 >> 26) & 0xFFFFFFFFFFFFFFFF
    state0 = state1 & 0xFFFFFFFFFFFFFFFF
    state1 = s1 & 0xFFFFFFFFFFFFFFFF
    return state0, state1, state0  # output is new state0
```

### analysis: V8 XorShift128+ State Recovery (Math.random Prediction) (implementation 2)

Apply the documented v8 xorshift128+ state recovery (math.random prediction) technique with challenge-specific parameters and inspect the result.

```python
from z3 import *
from decimal import Decimal
import struct

def to_double(value):
    double_bits = (value >> 12) | 0x3FF0000000000000
    return struct.unpack('d', struct.pack('> 52) & 0x7FF
        slvr.add(And(lower_m = calc, upper_e == 1024)))

    if slvr.check() == sat:
        m = slvr.model()
        return m[ostate0].as_long(), m[ostate1].as_long()
    return None, None

# Predict next values after state recovery
def predict_next(state0, state1, multiple, count):
    results = []
    for _ in range(count):
        state0, state1, output = xs128p(state0, state1)
        import math
        results.append(math.floor(multiple * to_double(output)))
    return results
```

### analysis: V8 XorShift128+ State Recovery (Math.random Prediction) (implementation 3)

Apply the documented v8 xorshift128+ state recovery (math.random prediction) technique with challenge-specific parameters and inspect the result.

```bash
# Collect observed values, reverse them (LIFO cache order), pipe to solver
cat observed_codes.txt | tac | python3 xs128p.py --multiple 100000

# Generate predictions from recovered state
python3 xs128p.py --multiple 100000 --gen ,,
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#v8-xorshift128-state-recovery-mathrandom-prediction

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
