# CTF Write-Up: Pickle Rick

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D238EF00C68DA712`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/pickle_rick_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/pickle_rick_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH) and 80 (HTTP)

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH) and 80 (HTTP)

## Objective

Reproduce the documented solution for CTF Write-Up: Pickle Rick and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Enumeration
- 4. Privileges Escalation
- 1 jerry tear

## Tools

nmap, gobuster, nikto, netcat, python, file

## Phases

### enumeration: 1. Enumeration

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH) and 80 (HTTP)

**Expected:** o

### privilege_escalation: 4. Privileges Escalation

I am now going to try and escalate to root. Let’s first list all the commands we can run as the root user: Luckily for us we can run everything as root without a password: If you navigate to the root directory we can find an interesting file called 3rd.txt: We have found the final flag in the root directory. Questions Answered: 1. What is the first ingredient that Rick needs? mr. meeseek hair 2. What is the second ingredient in Rick’s potion?

**Expected:** o

### analysis: 1 jerry tear

3. What is the last and final ingredient? fleeb juice Completing the Pickle Rick CTF was a thrilling and educational experience. It reinforced my skills in enumeration, web exploitation, privileges escalation, and more. I had a bunch of fun doing this challenge and I highly recommend this challenge to anyone looking to enhance their basic penetration testing skills. Feel free to reach out to me if you need any help or have any feedback. Happy hacking!

**Expected:** o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/pickle_rick_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/pickle_rick_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
