# CTF Crypto - PRNG Attacks (CTF-Era Techniques) - MT19937 State Recovery via Constraint Propagation (HITCON 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A5E9D5F1BD29FC7`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/prng-attacks.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#mt19937-state-recovery-via-constraint-propagation-hitcon-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server generates problems that leak 24-120 bits of PRNG output per round (e.g., partial bit-patterns, subset sums, modular reductions). Rather than collecting 624 full 32-bit outputs, model the MT state as an array of per-cell candidate sets and propagate constraints bidirectionally through the MT recurrence.

## Concept

Apply the documented MT19937 State Recovery via Constraint Propagation (HITCON 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented MT19937 State Recovery via Constraint Propagation (HITCON 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server generates problems that leak 24-120 bits of PRNG output per round (e.g., partial bit-patterns, subset sums, modular reductions). Rather than collecting 624 full 32-bit outpu
- MT19937 State Recovery via Constraint Propagation (HITCON 2017)

## Tools

python

## Phases

### analysis: Recognize MT19937 State Recovery via Constraint Propagation (HITCON 2017)

Server generates problems that leak 24-120 bits of PRNG output per round (e.g., partial bit-patterns, subset sums, modular reductions). Rather than collecting 624 full 32-bit outputs, model the MT state as an array of per-cell candidate sets and propagate constraints bidirectionally through the MT recurrence.

### exploitation: MT19937 State Recovery via Constraint Propagation (HITCON 2017)

Apply the documented mt19937 state recovery via constraint propagation (hitcon 2017) technique with challenge-specific parameters and inspect the result.

**Expected:** state[i] = state[i-624] XOR twist(state[i-624], state[i-623])

### analysis: MT19937 State Recovery via Constraint Propagation (HITCON 2017) (implementation 2)

Apply the documented mt19937 state recovery via constraint propagation (hitcon 2017) technique with challenge-specific parameters and inspect the result.

```python
# Model: each state word starts as a set of 2^32 candidates
# Partial observation: narrow candidates for observed indices
# Propagate: for each constrained cell, narrow related cells

def propagate_forward(state_candidates, idx):
    """MT: state[idx+624] = f(state[idx], state[idx+1])"""
    for s0 in state_candidates[idx]:
        for s1 in state_candidates[idx + 1]:
            new_val = mt_twist(s0, s1)
            state_candidates[idx + 624].add(new_val)

def propagate_backward(state_candidates, idx):
    """Invert MT twist to constrain earlier states from later ones."""
    for val in state_candidates[idx]:
        # Recover state[idx-624] given state[idx] and state[idx-623]
        for s1 in state_candidates[idx - 623]:
            s0 = mt_untwist(val, s1)
            state_candidates[idx - 624].add(s0)

# After ~20 partial observations across different positions:
# Most cells converge to single candidates → full state determined
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/prng-attacks.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/prng-attacks.md#mt19937-state-recovery-via-constraint-propagation-hitcon-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
