# HITCON CTF 2014: 24

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B9EA78D65DA8032`
> Repository: ctfs/write-ups-2014
> Original path: hitcon-ctf-2014/24/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/24/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hitcon CTF 2014
**Difficulty:** 

## Description

Okay, so we’re supposed to enter digits and some operators only. Oh, and our input must evaluate to 24. That makes sense. Some further testing confirms that this is a Python script: This is useful, because it means we’re not limited to the -, +, *, and / operators — we can use Python’s and // too! We have to solve 24 of these puzzles in just 2 minutes. Let’s write a script for it. (TODO) The flag is <REDACTED_FLAG>.

## Concept

Okay, so we’re supposed to enter digits and some operators only. Oh, and our input must evaluate to 24. That makes sense. Some further testing confirms that this is a Python script: This is useful, because it means we’re not limited to the -, +, *, and / operators — we can use Python’s and // too! We have to solve 24 of these puzzles in just 2 minutes. Let’s write a script for it. (TODO) The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for HITCON CTF 2014: 24 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, file

## Phases

### analysis: Write-up

Okay, so we’re supposed to enter digits and some operators only. Oh, and our input must evaluate to 24. That makes sense. Some further testing confirms that this is a Python script: This is useful, because it means we’re not limited to the -, +, *, and / operators — we can use Python’s and // too! We have to solve 24 of these puzzles in just 2 minutes. Let’s write a script for it. (TODO) The flag is <REDACTED_FLAG>.

```bash
nc {target_ip} 2424
===================================================
===           Welcome to the 24 game!           ===
=== You have 2 minutes to answer all questions. ===
===================================================

Question (1 of 24): [9, 1, 3, 2]
Answer: 9,1,3,2
ERROR!!! Answer should match [-+*/0-9()]+
```

### analysis: Write-up (command 2)

Okay, so we’re supposed to enter digits and some operators only. Oh, and our input must evaluate to 24. That makes sense. Some further testing confirms that this is a Python script: This is useful, because it means we’re not limited to the -, +, *, and / operators — we can use Python’s and // too! We have to solve 24 of these puzzles in just 2 minutes. Let’s write a script for it. (TODO) The flag is <REDACTED_FLAG>.

```bash
nc {target_ip} 2424
===================================================
===           Welcome to the 24 game!           ===
=== You have 2 minutes to answer all questions. ===
===================================================

Question (1 of 24): [11, 9, 3, 11]
Answer: 11+9+3+11
ERROR!!! abs(eval(answer) - 24) >= 1e-15
```

### analysis: Write-up (command 3)

Okay, so we’re supposed to enter digits and some operators only. Oh, and our input must evaluate to 24. That makes sense. Some further testing confirms that this is a Python script: This is useful, because it means we’re not limited to the -, +, *, and / operators — we can use Python’s and // too! We have to solve 24 of these puzzles in just 2 minutes. Let’s write a script for it. (TODO) The flag is <REDACTED_FLAG>.

```bash
nc {target_ip} 2424
===================================================
===           Welcome to the 24 game!           ===
=== You have 2 minutes to answer all questions. ===
===================================================

Question (1 of 24): [5, 4, 2, 2]
Answer: 5*4+2+2
Great!
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hitcon-ctf-2014/24/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/24/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
