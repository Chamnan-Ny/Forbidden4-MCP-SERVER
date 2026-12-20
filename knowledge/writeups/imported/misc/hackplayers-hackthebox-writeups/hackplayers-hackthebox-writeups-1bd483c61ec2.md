# BLUNDER | Kaosam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AEB390D312A27C5F`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Blunder/kaosam-Blunder.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Blunder/kaosam-Blunder.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Let's start with an address nmap: In port 80, going to make an enumeration on the directories we find, with Dirbuster, an admin section on the website: Going instead to look for the extensions .txt we find the file todo.txt: You can therefore easily guess the presence of a user called fergus. In the admin section, which refers to the login, I tried to make a bruteforce, following this article, with at the bottom the python code for the exploit: https://rastating.github.io/bludit-brute-force-mitigation-bypass/ Find the credentials, enter the reserved area: The website uses Bludit CMS. Looking for some possible CVE on Google, I found this: https://www.checkpoint.com/defense/advisories/public/2

## Concept

Let's start with an address nmap: In port 80, going to make an enumeration on the directories we find, with Dirbuster, an admin section on the website: Going instead to look for the extensions .txt we find the file todo.txt: You can therefore easily guess the presence of a user called fergus. In the admin section, which refers to the login, I tried to make a bruteforce, following this article, with at the bottom the python code for the exploit: https://rastating.github.io/bludit-brute-force-mitigation-bypass/ Find the credentials, enter the reserved area: The website uses Bludit CMS. Looking for some possible CVE on Google, I found this: https://www.checkpoint.com/defense/advisories/public/2

## Objective

Reproduce the documented solution for BLUNDER | Kaosam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- https://www.hackthebox.eu/home/users/profile/149676

## Tools

nmap, python, file

## Phases

### analysis: https://www.hackthebox.eu/home/users/profile/149676

Let's start with an address nmap: In port 80, going to make an enumeration on the directories we find, with Dirbuster, an admin section on the website: Going instead to look for the extensions .txt we find the file todo.txt: You can therefore easily guess the presence of a user called fergus. In the admin section, which refers to the login, I tried to make a bruteforce, following this article, with at the bottom the python code for the exploit: https://rastating.github.io/bludit-brute-force-miti

**Expected:** su hugo
...
Sorry, user hugo is not allowed to execute '/bin/bash' as root on
blunder.

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Blunder/kaosam-Blunder.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Blunder/kaosam-Blunder.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
