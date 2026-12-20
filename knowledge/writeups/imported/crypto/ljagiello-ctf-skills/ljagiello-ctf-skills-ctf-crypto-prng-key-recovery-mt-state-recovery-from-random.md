# CTF Crypto - PRNG & Key Recovery - MT State Recovery from random.random() Floats via GF(2) Matrix (PHD CTF Quals 2012)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1BB883CB2C773F8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#mt-state-recovery-from-randomrandom-floats-via-gf2-matrix-phd-ctf-quals-2012
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server exposes random.random() float outputs (e.g., via an API endpoint). Standard MT untemper requires 624 × 32-bit integer outputs, but random.random() produces 53-bit floats — truncating each to 8 usable bits per observation. A precomputed GF(2) magic matrix maps observed byte values back to the 624-word MT state.

## Concept

Apply the documented MT State Recovery from random.random() Floats via GF(2) Matrix (PHD CTF Quals 2012) technique when a challenge shows the same pattern.

## Objective

Apply the documented MT State Recovery from random.random() Floats via GF(2) Matrix (PHD CTF Quals 2012) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Server exposes random.random() float outputs (e.g., via an API endpoint). Standard MT untemper requires 624 × 32-bit integer outputs, but random.random() produces 53-bit floats — t
- MT State Recovery from random.random() Floats via GF(2) Matrix (PHD CTF Quals 2012)

## Tools

python

## Phases

### analysis: Recognize MT State Recovery from random.random() Floats via GF(2) Matrix (PHD CTF Quals 2012)

Server exposes random.random() float outputs (e.g., via an API endpoint). Standard MT untemper requires 624 × 32-bit integer outputs, but random.random() produces 53-bit floats — truncating each to 8 usable bits per observation. A precomputed GF(2) magic matrix maps observed byte values back to the 624-word MT state.

### exploitation: MT State Recovery from random.random() Floats via GF(2) Matrix (PHD CTF Quals 2012)

Apply the documented mt state recovery from random.random() floats via gf(2) matrix (phd ctf quals 2012) technique with challenge-specific parameters and inspect the result.

```python
import random, gzip, hashlib

# Load precomputed GF(2) magic matrix (from github.com/fx5/not_random)
f = gzip.GzipFile("magic_data", "r")
magic = eval(f.read())
f.close()

def rebuild_from_floats(floats):
    """Convert float observations to byte values, then recover MT state."""
    vals = [int(f * 256) for f in floats]  # truncate to 8-bit
    return rebuild_random(vals)

def rebuild_random(vals):
    """Recover MT19937 state from 3360+ byte observations using GF(2) matrix."""
    def getbit(bit):
        assert bit >= 0
        return (vals[bit // 8] >> (7 - bit % 8)) & 1
    state = []
    for i in range(624):
        val = 0
        data = magic[i % 2]
        for bit in data:
            val '%.16f' % my_random.random()).encode()).hexdigest()
reset_url = f'http://target/reset/{user_id}-{token}/'
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng.md#mt-state-recovery-from-randomrandom-floats-via-gf2-matrix-phd-ctf-quals-2012

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
