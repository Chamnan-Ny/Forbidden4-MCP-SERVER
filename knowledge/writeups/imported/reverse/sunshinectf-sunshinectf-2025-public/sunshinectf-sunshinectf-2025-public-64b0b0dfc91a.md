# missioncritical 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3625C96AA87963E`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: RE/missioncritical1/writeup.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/missioncritical1/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

Public sunshinectf 2025 public write-up for missioncritical 1.

## Concept

strings chall | grep "sun" will yield the method in which the flag is constructed Poking around further with strings will yield the following: From there, just piece it together

## Objective

Reproduce the documented solution for missioncritical 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

gdb, strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** [marcial@arch ~/desktop/cyber/sunshine/SunshineCTF-2025-Private/RE/missioncritical]$ strings chall | grep "sun"
<REDACTED_FLAG>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [marcial@arch ~/desktop/cyber/sunshine/SunshineCTF-2025-Private/RE/missioncritical]$ strings chall | less
...
u3UH
3131
s4t3ll1t3
e4sy
<REDACTED_FLAG>
Enter satellite command:
Access Granted!
:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
gdb ./chall
break strcmp
run
# Enter any input (e.g., "test")
# Flag appears in RSI register: <REDACTED_FLAG>
```

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `RE/missioncritical1/writeup.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/RE/missioncritical1/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
