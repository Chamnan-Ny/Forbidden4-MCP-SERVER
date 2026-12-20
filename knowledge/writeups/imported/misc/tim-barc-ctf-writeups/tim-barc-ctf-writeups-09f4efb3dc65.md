# CTF Write-Up: ColddBox: Easy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C97B5ED5AF5FE59B`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/colddbox_thm_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/colddbox_thm_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 80 (HTTP) and 4512 (SSH)

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 80 (HTTP) and 4512 (SSH)

## Objective

Reproduce the documented solution for CTF Write-Up: ColddBox: Easy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Enumeration
- 4. Privilege Escalation

## Tools

nmap, gobuster, netcat, file, hydra

## Phases

### enumeration: 1. Enumeration

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 80 (HTTP) and 4512 (SSH)

**Expected:** o

### privilege_escalation: 4. Privilege Escalation

I am now going to try and escalate to root. If you enter ‘sudo -l’ you can find a list of commands that c0ldd can run as the root user without needing to provide a password: If we visit GTFOBins and search for ftp, you can see that we can use this to elevate to root (note! This is not the only method to gain root privileges): If you enter the above commands into the ssh terminal, you can see that we are now root: Now all we have to do is navigate to the root directory to find the final flag: Que

**Expected:** o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/colddbox_thm_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/colddbox_thm_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
