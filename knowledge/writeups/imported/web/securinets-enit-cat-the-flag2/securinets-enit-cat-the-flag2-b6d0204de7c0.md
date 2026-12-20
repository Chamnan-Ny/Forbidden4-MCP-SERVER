# WALKTHROUGH

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B5FE061CB656B65`
> Repository: securinets-enit/cat-the-flag2
> Original path: threat-intel/ghabra/WALKTHROUGH.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/threat-intel/ghabra/WALKTHROUGH.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Although I'm not a blue teamer or trying to land a blue teaming job, but I enjoy reading and consuming blue teaming content as it highly benefits my red teaming thinking process and my overall skills in networking. I've noticed that blue teaming is considered to be digital forensics in CTFs, so I decided to introduce this field in our CTF. For this challenge, It is an easy one, nothing very technical to analyse or to extract, you just need to dig and find the right resources. In most of the challenges, you just need the right report/blog. I tried my best to find stories that have missmatching references so the players don't get confused.

## Concept

Although I'm not a blue teamer or trying to land a blue teaming job, but I enjoy reading and consuming blue teaming content as it highly benefits my red teaming thinking process and my overall skills in networking. I've noticed that blue teaming is considered to be digital forensics in CTFs, so I decided to introduce this field in our CTF. For this challenge, It is an easy one, nothing very technical to analyse or to extract, you just need to dig and find the right resources. In most of the challenges, you just need the right report/blog. I tried my best to find stories that have missmatching references so the players don't get confused.

## Objective

Reproduce the documented solution for WALKTHROUGH and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

file, dig

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** questions := []question{
{"which is the reference for this group?", "APT41"},
{"Researchers claim this is a state-sponsored group. what is their spoken language?", "Chinese"},
{"As of August, 2025, there are 3 associated groups for this APT. Wicked Panda, BARIUM. What is the third one?", "Brass Typhoon"},
{"When was the last time this APT has been seen?", "June 2024"},
{"How many compaigns did this apt peform?", "2"},
{"What was the name of the compaign the HQ called you about? Format ( APT** ) example: APT10 SALUT.", "APT41 DUST"},
{"what is its ID on the MITRE?", "C0040"},
{"When did it start? format: month year, example 05/1999.", "01/2023"},
{"In order to execute their malware, they used two known web shells. What is their names? format: NAME1, NAME2.", "ANTSWORD, BLUEBEAM"},
{"In order to establish a connection between the victim and thei C2 servers, What was the dropper used?", "DUSTPAN"},
{"In order to get DUSTPAN on the victim's host, they ran certutil.exe to download DUSTPAN? what is the technique used? format: T****", "T1105"},
{"DUSTPAN was disguised as a legitimate binary named conn.exe. what is the technique used ? format T****.*** answer: 1036.004*", "T1036.004"

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `threat-intel/ghabra/WALKTHROUGH.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/threat-intel/ghabra/WALKTHROUGH.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
