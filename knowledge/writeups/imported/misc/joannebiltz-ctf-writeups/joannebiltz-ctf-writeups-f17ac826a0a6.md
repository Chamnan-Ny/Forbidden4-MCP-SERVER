# Dialtone (warmup, 945 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC8140E929D46CBA`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/warmup_dialtone/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/warmup_dialtone/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The file is a .wav with a long string of dial tone sounds. I ran the .wav through a DTMF Tones Detector and got the following string of numbers: 13040004482820197714705083053746380382743933853520408575731743622366387462228661894777288573 This is obviously not alphabet substitution (a-z, 1-26). Not sure what it is. Used a dialtone decoder from github to see if the results were the same and they were. Did some googling and found that the big integer can be the issue. Convert the BigInt number to hex using Big number converter then from hex in CyberChef.

## Concept

The file is a .wav with a long string of dial tone sounds. I ran the .wav through a DTMF Tones Detector and got the following string of numbers: 13040004482820197714705083053746380382743933853520408575731743622366387462228661894777288573 This is obviously not alphabet substitution (a-z, 1-26). Not sure what it is. Used a dialtone decoder from github to see if the results were the same and they were. Did some googling and found that the big integer can be the issue. Convert the BigInt number to hex using Big number converter then from hex in CyberChef.

## Objective

Reproduce the documented solution for Dialtone (warmup, 945 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, cyberchef

## Phases

### exploitation: Solution

The file is a .wav with a long string of dial tone sounds. I ran the .wav through a DTMF Tones Detector and got the following string of numbers: 13040004482820197714705083053746380382743933853520408575731743622366387462228661894777288573 This is obviously not alphabet substitution (a-z, 1-26). Not sure what it is. Used a dialtone decoder from github to see if the results were the same and they were. Did some googling and found that the big integer can be the issue. Convert the BigInt number to h

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/warmup_dialtone/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/warmup_dialtone/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
