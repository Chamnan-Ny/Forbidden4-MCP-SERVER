# CTF Write-Up: LazyAdmin

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C27A1252450D6038`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/lazyadmin_ctf.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/lazyadmin_ctf.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH) and 80 (HTTP)

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH) and 80 (HTTP)

## Objective

Reproduce the documented solution for CTF Write-Up: LazyAdmin and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Enumeration
- 6. Privileges Escalation

## Tools

nmap, gobuster, netcat, python, file

## Phases

### enumeration: 1. Enumeration

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH) and 80 (HTTP)

**Expected:** o

### privilege_escalation: 6. Privileges Escalation

Let’s now try to escalate to root. I started off by listing all the commands the user can run as root: This tells us that we can run /usr/bin/perl /home/itguy/backup.pl as root without a password. Let’s navigate to this script and see what it contains: Unfortunately, we can’t edit this script, but as you can see, this perl script simply executes a bash script found in /etc/copy.sh so let’s try and edit that: This script does contain a reverse shell which we can use, but since this runs as root I

**Expected:** o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/lazyadmin_ctf.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/lazyadmin_ctf.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
