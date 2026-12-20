# CTF Write-Up: Easy Peasy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6757D291B9B3A6AC`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/easy_peasy_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/easy_peasy_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 80 (HTTP), 6498 (SSH), and 65524 (HTTP)

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 80 (HTTP), 6498 (SSH), and 65524 (HTTP)

## Objective

Reproduce the documented solution for CTF Write-Up: Easy Peasy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Enumeration
- 4. Privileges Escalation

## Tools

nmap, gobuster, netcat, file, binwalk, steghide, john, cyberchef

## Phases

### enumeration: 1. Enumeration

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 80 (HTTP), 6498 (SSH), and 65524 (HTTP)

**Expected:** o

### privilege_escalation: 4. Privileges Escalation

The last flag requires us to be root, so let’s attempt to escalate to root. I tried to find binaries with the SUID bit set, among other things, but after some exploring I found a secretcronjob script that we can use to invoke a shell with root privileges: I simply found a bash reverse shell script from pentest monkey and copied into the file using nano (you can also just echo the line): I then started a netcat listener on my local machine: And after a moment, we have received a connection: I nav

**Expected:** o
...
o
...
o
...
o
...
o
...
o
...
o
...
o
...
o
...
o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/easy_peasy_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/easy_peasy_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
