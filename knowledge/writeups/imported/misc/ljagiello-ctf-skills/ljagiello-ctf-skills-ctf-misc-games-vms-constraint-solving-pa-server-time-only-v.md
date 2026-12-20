# CTF Misc - Games, VMs & Constraint Solving (Part 2) - Server Time-Only Validation Bypass (BYPASS CTF 2025)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-118354D3A2A65971`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/games-and-vms-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#server-time-only-validation-bypass-bypass-ctf-2025
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Level Devil): Side-scrolling game requiring traversal of a map. Server validates that enough time has elapsed (map_length / speed) but doesn't verify actual movement.

## Concept

Apply the documented Server Time-Only Validation Bypass (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Objective

Apply the documented Server Time-Only Validation Bypass (BYPASS CTF 2025) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Level Devil): Side-scrolling game requiring traversal of a map. Server validates that enough time has elapsed (map_length / speed) but doesn't verify actual movement.
- Server Time-Only Validation Bypass (BYPASS CTF 2025)

## Tools

python

## Phases

### analysis: Recognize Server Time-Only Validation Bypass (BYPASS CTF 2025)

(Level Devil): Side-scrolling game requiring traversal of a map. Server validates that enough time has elapsed (map_length / speed) but doesn't verify actual movement.

### exploitation: Server Time-Only Validation Bypass (BYPASS CTF 2025)

Apply the documented server time-only validation bypass (bypass ctf 2025) technique with challenge-specific parameters and inspect the result.

```python
import requests
import time

TARGET = "https://target.example.com"

s = requests.Session()
r = s.post(f"{TARGET}/api/start")
session_id = r.json().get('session_id')

# Wait for required traversal time (e.g., 4800px / 240px/s = 20s + margin)
time.sleep(25)

s.post(f"{TARGET}/api/collect_flag", json={'session_id': session_id})
r = s.post(f"{TARGET}/api/win", json={'session_id': session_id})
print(r.json().get('flag'))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/games-and-vms-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/games-and-vms-2.md#server-time-only-validation-bypass-bypass-ctf-2025

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
