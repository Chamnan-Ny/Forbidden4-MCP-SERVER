# Magikarp Ground Mission

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E162C606EB0F001`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: General Skills/Magikarp Ground Mission/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/General%20Skills/Magikarp%20Ground%20Mission/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Do you know how to move between directories and read files in the shell? Start the container, ssh to it, and then ls once connected to begin. Login via ssh as ctf-player with the password, 6d448c9c

## Concept

Do you know how to move between directories and read files in the shell? Start the container, ssh to it, and then ls once connected to begin. Login via ssh as ctf-player with the password, 6d448c9c

## Objective

Reproduce the documented solution for Magikarp Ground Mission and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach

## Phases

### analysis: Approach

Hmm start by connecting to the server with ssh ctf-player@venus.picoctf.net -p 50713 and 6d448c9c as the password like the question says. Using ls lists 1of3.flag.txt instructions-to-2of3.txt With cat 1of3.flag.txt, we get cat instructions-to-2of3.txt says I typed in cd .. (go back a directory) then ls -a (list all because I have trust issues with hidden files) and came across 3of3.flag.txt cat 3of3.flag.txt gave I kept going back (with cd ..) and listing the files and directories (ls -a) until

**Expected:** <REDACTED_FLAG>
...
0ut_0f_\/\/4t3r_

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `General Skills/Magikarp Ground Mission/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/General%20Skills/Magikarp%20Ground%20Mission/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
