# picoCTF – Bytemancy 1 (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-41CCD8DE66A697BC`
> Repository: La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC
> Original path: General Skills/bytemancy_1.md
> Source: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/bytemancy_1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge provides a Python program and a remote service: nc foggy-cliff.picoctf.net 52563 When connecting, the program prints: Send me ASCII DECIMAL 101 1751 times, side-by-side, no space.

## Concept

The challenge provides a Python program and a remote service: nc foggy-cliff.picoctf.net 52563 When connecting, the program prints: Send me ASCII DECIMAL 101 1751 times, side-by-side, no space.

## Objective

Reproduce the documented solution for picoCTF – Bytemancy 1 (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation Strategy
- Solution

## Tools

netcat, python

## Phases

### exploitation: Exploitation Strategy

Manually typing 1751 characters is impractical, so we use a one-liner.

### exploitation: Solution

Using Python: python3 -c 'print("e"*1751)' | nc foggy-cliff.picoctf.net 52563 This: 1. Generates 1751 e characters 2. Pipes them into the netcat connection 3. Sends the correct input automatically

## Lessons Learned

- ASCII encoding maps numbers to characters
- Repetition patterns often appear in CTF challenges
- Python one-liners are extremely useful for generating large inputs quickly
- Understanding hex (\x65) vs decimal (101) is important for byte-level challenges

## Source

- Repository: `La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC`
- Path: `General Skills/bytemancy_1.md`
- Commit: `d7983165cb1784b022a2faaf485b62fcc30280e2`
- URL: https://github.com/La-Salle-Cyber-Security/PicoCTF-Writeups-2026-LSCSC/blob/d7983165cb1784b022a2faaf485b62fcc30280e2/General%20Skills/bytemancy_1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
