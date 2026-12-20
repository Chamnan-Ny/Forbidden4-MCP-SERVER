# Challenge 8: DAMAZE — The Infinite Archive (Organizer Summary)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23FCC20A71463363`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge8_damaze/CHALLENGE_SUMMARY.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge8_damaze/CHALLENGE_SUMMARY.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Category: Digital Forensics Difficulty: Medium–Hard (automation encouraged) Points: 400 Starting file: media_files/damaze_start.zip Final flag: <REDACTED_FLAG>

## Concept

A deep archive maze with branching paths and mixed formats. Players automate extraction, follow continue branches, and decode periodic passwords. The continue folder name contains the token used as the password when needed.

## Objective

Reproduce the documented solution for Challenge 8: DAMAZE — The Infinite Archive (Organizer Summary) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python3 solution_files/build_maze.py
# Output: Forensics/challenge8_damaze/media_files/damaze_start.zip
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python3 solution_files/solver.py --input media_files/damaze_start.zip
# Should eventually print READ_ME.txt containing the flag.
```

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge8_damaze/CHALLENGE_SUMMARY.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge8_damaze/CHALLENGE_SUMMARY.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
