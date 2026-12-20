# You've Been Ramsomwared (stego)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5C233DE8A7594CF7`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/stego_youve_been_ransomwared/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_youve_been_ransomwared/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

DEADFACE is taunting GlitterCo with their latest ransomware attack. According to our intel, the attackers like to leave a calling card in their attacks. If we can figure out which DEADFACE actor executed this attack, we might be able to figure out a way around paying. Can you find anything in this screenshot that might point to which attacker ran this ransomware attack? You are given a png file.

## Concept

DEADFACE is taunting GlitterCo with their latest ransomware attack. According to our intel, the attackers like to leave a calling card in their attacks. If we can figure out which DEADFACE actor executed this attack, we might be able to figure out a way around paying. Can you find anything in this screenshot that might point to which attacker ran this ransomware attack? You are given a png file.

## Objective

Reproduce the documented solution for You've Been Ramsomwared (stego) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Did all of the usual stego tools and found nothing interesting. Loaded the file into Aperi Solve and found a bunch of binary numbers at the bottom of the photo. Converts to This ransomware brought to you by mirveal.

**Expected:** 01010100 01101000 01101001 01110011 00100000 01110010 01100001 01101110 01110011 01101111 01101101 01110111 01100001 01110010 01100101 00100000 01100010 01110010 01101111 01110101 01100111 01101000 01110100 00100000 01110100 01101111 00100000 01111001 01101111 01110101 00100000 01100010 01111001 00100000 01101101 01101001 01110010 01110110 01100101 01100001 01101100 00101110

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/stego_youve_been_ransomwared/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_youve_been_ransomwared/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
