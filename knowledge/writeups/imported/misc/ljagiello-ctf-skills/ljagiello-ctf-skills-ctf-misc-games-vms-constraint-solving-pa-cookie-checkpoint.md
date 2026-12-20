# CTF Misc - Games, VMs & Constraint Solving (Part 2) - Cookie Checkpoint Game Brute-Forcing (BYPASS CTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CA47B87574AE4227`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#cookie-checkpoint-game-brute-forcing-bypass-ctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Signal from the Deck): Server-side game where selecting tiles increases score. Incorrect choice resets the game. Score tracked via session cookies.

## Concept

Apply the documented Cookie Checkpoint Game Brute-Forcing (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Cookie Checkpoint Game Brute-Forcing (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Signal from the Deck): Server-side game where selecting tiles increases score. Incorrect choice resets the game. Score tracked via session cookies.
- Cookie Checkpoint Game Brute-Forcing (BYPASS CTF 2025)

## Tools

python

## Phases

### analysis: Recognize Cookie Checkpoint Game Brute-Forcing (BYPASS CTF 2025)

(Signal from the Deck): Server-side game where selecting tiles increases score. Incorrect choice resets the game. Score tracked via session cookies.

### exploitation: Cookie Checkpoint Game Brute-Forcing (BYPASS CTF 2025)

Apply the documented cookie checkpoint game brute-forcing (bypass ctf 2025) technique with challenge-specific parameters and inspect the result.

```python
import requests

URL = "https://target.example.com"

def solve():
    s = requests.Session()
    s.post(f"{URL}/api/new")

    while True:
        data = s.get(f"{URL}/api/signal").json()
        if data.get('done'):
            break

        checkpoint = s.cookies.get_dict()

        for tile_id in range(1, 10):
            r = s.post(f"{URL}/api/click", json={'clicked': tile_id})
            res = r.json()

            if res.get('correct'):
                if res.get('done'):
                    print(f"FLAG: {res.get('flag')}")
                    return
                break
            else:
                s.cookies.clear()
                s.cookies.update(checkpoint)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#cookie-checkpoint-game-brute-forcing-bypass-ctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
