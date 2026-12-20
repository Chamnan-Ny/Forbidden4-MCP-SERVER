# CTF Misc - Games, VMs & Constraint Solving (Part 3) - Benford's Law Frequency Distribution Bypass (iCTF 2013)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D19C8F3C97C8D64C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#benfords-law-frequency-distribution-bypass-ictf-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server validates that input digit frequency matches Benford's Law distribution (+-5% tolerance). Craft input with correct digit distribution to pass the check.

## Concept

Apply the documented Benford's Law Frequency Distribution Bypass (iCTF 2013) technique when a challenge shows the same pattern.

## Objective

Apply the documented Benford's Law Frequency Distribution Bypass (iCTF 2013) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server validates that input digit frequency matches Benford's Law distribution (+-5% tolerance). Craft input with correct digit distribution to pass the check.
- Benford's Law Frequency Distribution Bypass (iCTF 2013)

## Tools

python

## Phases

### analysis: Recognize Benford's Law Frequency Distribution Bypass (iCTF 2013)

Server validates that input digit frequency matches Benford's Law distribution (+-5% tolerance). Craft input with correct digit distribution to pass the check.

### exploitation: Benford's Law Frequency Distribution Bypass (iCTF 2013)

Apply the documented benford's law frequency distribution bypass (ictf 2013) technique with challenge-specific parameters and inspect the result.

```python
import random

# Benford's Law: P(d) = log10(1 + 1/d) for leading digit d (1-9)
import math; benford = {d: 100 * math.log10(1 + 1/d) for d in range(1, 10)}
# Approx: 1→30%, 2→18%, 3→12%, 4→10%, 5→8%, 6→7%, 7→6%, 8→5%, 9→5%

def generate_benford_compliant(length=1000):
    digits = []
    for d, pct in benford.items():
        digits.extend([str(d)] * int(length * pct / 100))
    random.shuffle(digits)
    return ''.join(digits[:length])
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#benfords-law-frequency-distribution-bypass-ictf-2013

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
