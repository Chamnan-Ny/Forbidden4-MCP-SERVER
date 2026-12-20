# CTF Write-Up: Bounty Hacker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48119FE659052493`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/bounty_hacker_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/bounty_hacker_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), and 80 (http)

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), and 80 (http)

## Objective

Reproduce the documented solution for CTF Write-Up: Bounty Hacker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Enumeration
- 5. Additional Information
- SSH

## Tools

nmap, file, hydra

## Phases

### enumeration: 1. Enumeration

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), and 80 (http)

**Expected:** o

### analysis: 5. Additional Information

It is important to not that port 80 (aka HTTP) had no significance for this challenge: Questions Answered: 1. Who wrote the task list? lin 2. What service can you Bruteforce with the text file found?

**Expected:** o

### analysis: SSH

3. What is the users password? RedDr4gonSynd1cat3 4. user.txt <REDACTED_FLAG> 5. root.txt <REDACTED_FLAG> This CTF was a great exercise to test my penetration skills concerning SSH and privilege escalation. I hope this write-up proves useful for those looking to understand the process. Happy hacking!

**Expected:** o
...
o
...
o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/bounty_hacker_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/bounty_hacker_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
