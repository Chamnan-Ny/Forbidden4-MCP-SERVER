# CTF Misc - Games, VMs & Constraint Solving (Part 3) - 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2BB937B6184B3423`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#100-prisoners-problem-cycle-following-strategy-sharif-ctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The classic 100 prisoners problem appears in CTF challenges as an "impossible" probability game:

## Concept

Apply the documented 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- The classic 100 prisoners problem appears in CTF challenges as an "impossible" probability game:
- 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)

## Tools

python

## Phases

### analysis: Recognize 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)

The classic 100 prisoners problem appears in CTF challenges as an "impossible" probability game:

### exploitation: 100 Prisoners Problem / Cycle-Following Strategy (Sharif CTF 2016)

Apply the documented 100 prisoners problem / cycle-following strategy (sharif ctf 2016) technique with challenge-specific parameters and inspect the result.

```python
def solve_prisoners(boxes):
    """Follow cycle starting from own number"""
    N = len(boxes)
    results = []
    for prisoner in range(N):
        current = prisoner
        found = False
        for _ in range(N // 2):
            if boxes[current] == prisoner:
                found = True
                break
            current = boxes[current]  # Follow the cycle
        results.append(found)
    return all(results)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-3.md#100-prisoners-problem-cycle-following-strategy-sharif-ctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
