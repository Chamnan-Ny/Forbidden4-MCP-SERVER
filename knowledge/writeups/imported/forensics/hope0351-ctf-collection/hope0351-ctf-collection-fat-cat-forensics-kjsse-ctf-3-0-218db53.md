# FAT CAT (Forensics)- KJSSE CTF 3.0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8907222FF874411D`
> Repository: Hope0351/CTF-collection
> Original path: 05-forensics/writeups/medium/fat-cat-forensics-kjsse-ctf-3-0-389909256dc5.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/05-forensics/writeups/medium/fat-cat-forensics-kjsse-ctf-3-0-389909256dc5.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Join Medium for free to get updates from this writer. Remember me for faster sign in When I was about to give up and go to next challenge, I thought of using one last technique — Extracting data through LSB techniques. I used the following tool for this: StegOnline Stegonline — George Om* On uploading the final image, we get an option to check it on different bit planes. On checking it for “Red 0”, we can see the flag written on it clearly. Flag found😇* Let’s Connect: Linkedin: Vedant Pillai | LinkedIn Github: Codewith-Vedant (Vedant Pillai)

## Concept

Reproduce the documented solution for FAT CAT (Forensics)- KJSSE CTF 3.0 and recover the flag.

## Objective

Reproduce the documented solution for FAT CAT (Forensics)- KJSSE CTF 3.0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings, file, binwalk, zsteg, foremost, dig

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Command:
zsteg -a chall.png

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Command:
binwalk -e chall.png

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `05-forensics/writeups/medium/fat-cat-forensics-kjsse-ctf-3-0-389909256dc5.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/05-forensics/writeups/medium/fat-cat-forensics-kjsse-ctf-3-0-389909256dc5.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
