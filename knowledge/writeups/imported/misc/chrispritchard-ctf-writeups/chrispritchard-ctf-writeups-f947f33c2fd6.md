# Break Out The Cage

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A05F820F36337CC4`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/breakoutthecage1.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/breakoutthecage1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** TryHackMe
**Difficulty:** 

## Description

1. nmap revealed 21, 22 and 80 2. nikto and dirb on the website revealed a few listable folders, including /scripts and /contracts, which contained nothing (movie contracts in the first instance) 3. ftp allowed anonymous, and contained a single file dad_tasks 4. This file was base 64 encoded, and then looked vignere encoded. I broke the latter with https://www.guballa.de/vigenere-solver which revealed the password namelesstwo 5. This gave a list of humourous tasks, and what I guessed successfully was the ssh password: <REDACTED_SECRET> 6. From the website I knew this user's name was weston and so I successfully logged in with that user.

## Concept

1. nmap revealed 21, 22 and 80 2. nikto and dirb on the website revealed a few listable folders, including /scripts and /contracts, which contained nothing (movie contracts in the first instance) 3. ftp allowed anonymous, and contained a single file dad_tasks 4. This file was base 64 encoded, and then looked vignere encoded. I broke the latter with https://www.guballa.de/vigenere-solver which revealed the password namelesstwo 5. This gave a list of humourous tasks, and what I guessed successfully was the ssh password: <REDACTED_SECRET> 6. From the website I knew this user's name was weston and so I successfully logged in with that user.

## Objective

Reproduce the documented solution for Break Out The Cage and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon

## Tools

nmap, dirb, nikto, netcat, python, file, sonic-visualiser

## Phases

### recon: Recon

1. nmap revealed 21, 22 and 80 2. nikto and dirb on the website revealed a few listable folders, including /scripts and /contracts, which contained nothing (movie contracts in the first instance) 3. ftp allowed anonymous, and contained a single file dad_tasks 4. This file was base 64 encoded, and then looked vignere encoded. I broke the latter with https://www.guballa.de/vigenere-solver which revealed the password namelesstwo 5. This gave a list of humourous tasks, and what I guessed successfull

**Expected:** revealed 21, 22 and 80 2.

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/breakoutthecage1.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/breakoutthecage1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
