# CTF Misc - Games, VMs & Constraint Solving (Part 3) - Levenshtein Distance Oracle Attack (SunshineCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81D2FCCCCA70AAD9`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#levenshtein-distance-oracle-attack-sunshinectf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Oracle responds with edit distance between guess and secret. Attack strategy:

## Concept

Apply the documented Levenshtein Distance Oracle Attack (SunshineCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Levenshtein Distance Oracle Attack (SunshineCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Oracle responds with edit distance between guess and secret. Attack strategy:
- Levenshtein Distance Oracle Attack (SunshineCTF 2016)

## Tools

python

## Phases

### analysis: Recognize Levenshtein Distance Oracle Attack (SunshineCTF 2016)

Oracle responds with edit distance between guess and secret. Attack strategy:

### exploitation: Levenshtein Distance Oracle Attack (SunshineCTF 2016)

Apply the documented levenshtein distance oracle attack (sunshinectf 2016) technique with challenge-specific parameters and inspect the result.

```python
# Determine which chars are present
for c in string.printable:
    d = oracle(c * length)
    count = length - d  # Number of times c appears
    if count > 0:
        chars[c] = count
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#levenshtein-distance-oracle-attack-sunshinectf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
