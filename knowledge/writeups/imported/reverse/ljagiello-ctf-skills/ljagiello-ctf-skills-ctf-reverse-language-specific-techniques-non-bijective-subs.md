# CTF Reverse - Language-Specific Techniques - Non-Bijective Substitution Cipher Reversing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8A131127832B3B6`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#non-bijective-substitution-cipher-reversing
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Coverup, Nullcon 2026): S-box/substitution table has collisions (multiple inputs map to same output).

## Concept

Apply the documented Non-Bijective Substitution Cipher Reversing technique when a challenge shows the same pattern.

## Objective

Apply the documented Non-Bijective Substitution Cipher Reversing technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Coverup, Nullcon 2026): S-box/substitution table has collisions (multiple inputs map to same output).
- Non-Bijective Substitution Cipher Reversing

## Tools

python

## Phases

### analysis: Recognize Non-Bijective Substitution Cipher Reversing

(Coverup, Nullcon 2026): S-box/substitution table has collisions (multiple inputs map to same output).

### exploitation: Non-Bijective Substitution Cipher Reversing

Apply the documented non-bijective substitution cipher reversing technique with challenge-specific parameters and inspect the result.

```python
sbox = [...]  # substitution table
if len(set(sbox)) < len(sbox):
    print("Non-bijective! Collisions exist.")
```

### analysis: Non-Bijective Substitution Cipher Reversing (implementation 2)

Apply the documented non-bijective substitution cipher reversing technique with challenge-specific parameters and inspect the result.

```python
from collections import defaultdict
rev_sub = defaultdict(list)
for i, v in enumerate(sbox):
    rev_sub[v].append(i)
# rev_sub[output] = [list of possible inputs]
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#non-bijective-substitution-cipher-reversing

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
