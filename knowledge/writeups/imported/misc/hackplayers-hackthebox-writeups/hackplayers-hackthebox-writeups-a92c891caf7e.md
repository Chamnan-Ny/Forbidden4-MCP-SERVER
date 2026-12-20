# Microsoft Word - Shocker writeup.docx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A30C2F1289AC2D1B`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Shocker/drx51-shocker.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Shocker/drx51-shocker.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The objectif is to pwned the machine. In other word it’s on blackbox , the favorite game of hackers ! So, let’s start ;)

## Concept

The objectif is to pwned the machine. In other word it’s on blackbox , the favorite game of hackers ! So, let’s start ;)

## Objective

Reproduce the documented solution for Microsoft Word - Shocker writeup.docx and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- FOUND: 0

## Tools

nmap, dirb, file

## Phases

### analysis: FOUND: 0

The second one with theses options : HC option corresponds to the HTML error • /cgi-bin/ corresponds to the default apache configuration in file. • • FUZZ.sh corresponds to what we want to find. wfuzz -w /home/user/Documents/pentesting/tools/web/dirb/wordlists/small.txt — hc 404 {target_ip}/cgi-bin/FUZZ.sh Wfuzz 2.1.3 — The Web Bruteforcer * Target: http://{target_ip}/cgi-bin/FUZZ.sh Total requests: 959 ID Response Lines Word Chars Request 00824: C=200 7 L 17 W 118 Ch “user” Total time: 4.882448

**Expected:** httpd.conf

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Shocker/drx51-shocker.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Shocker/drx51-shocker.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
