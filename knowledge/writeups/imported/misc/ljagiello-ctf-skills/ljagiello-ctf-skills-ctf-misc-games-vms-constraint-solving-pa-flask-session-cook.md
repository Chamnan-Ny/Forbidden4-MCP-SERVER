# CTF Misc - Games, VMs & Constraint Solving (Part 2) - Flask Session Cookie Game State Leakage (BYPASS CTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36674CE64557C67E`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#flask-session-cookie-game-state-leakage-bypass-ctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Hungry, Not Stupid): Flask game stores correct answers in signed session cookies. Use flask-unsign -d to decode the cookie and reveal server-side game state without playing.

## Concept

Apply the documented Flask Session Cookie Game State Leakage (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Flask Session Cookie Game State Leakage (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Hungry, Not Stupid): Flask game stores correct answers in signed session cookies. Use flask-unsign -d to decode the cookie and reveal server-side game state without playing.
- Flask Session Cookie Game State Leakage (BYPASS CTF 2025)

## Phases

### analysis: Recognize Flask Session Cookie Game State Leakage (BYPASS CTF 2025)

(Hungry, Not Stupid): Flask game stores correct answers in signed session cookies. Use flask-unsign -d to decode the cookie and reveal server-side game state without playing.

### exploitation: Flask Session Cookie Game State Leakage (BYPASS CTF 2025)

Apply the documented flask session cookie game state leakage (bypass ctf 2025) technique with challenge-specific parameters and inspect the result.

```bash
# Decode Flask session cookie (no secret needed for reading)
flask-unsign -d -c ''
```

### analysis: Flask Session Cookie Game State Leakage (BYPASS CTF 2025) (implementation 2)

Apply the documented flask session cookie game state leakage (bypass ctf 2025) technique with challenge-specific parameters and inspect the result.

Documented artifact:
{
  "all_food_pos": [{"x": 16, "y": 12}, {"x": 16, "y": 28}, {"x": 9, "y": 24}],
  "correct_food_pos": {"x": 16, "y": 28},
  "level": 0
}

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#flask-session-cookie-game-state-leakage-bypass-ctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
