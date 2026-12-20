# CTF Write-Up: Basic Pentesting

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A8E4E08FB7560E31`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/basic_pentesting_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/basic_pentesting_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), 139, and 445 (SMB), 8009, and 8080 (http)

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), 139, and 445 (SMB), 8009, and 8080 (http)

## Objective

Reproduce the documented solution for CTF Write-Up: Basic Pentesting and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Enumeration:
- 6. Privilege Escalation
- SSH

## Tools

nmap, gobuster, dirb, file, john, hydra, smbclient

## Phases

### enumeration: 1. Enumeration:

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), 139, and 445 (SMB), 8009, and 8080 (http)

**Expected:** o

### privilege_escalation: 6. Privilege Escalation

We can easily escalate to root by just entering sudo su like seen below: Questions Answered: 1. What is the name of the hidden directory on the web server? development 2. What is the username? jan 3. What is the password? armando 4. What service do you use to access the server?

**Expected:** o
...
o
...
o

### analysis: SSH

5. What is the name of the other user you found? kay 6. What is the final password you obtained? heresareallystrongpasswordthatfollowsthepasswordpolicy$$ This CTF was a great exercise to test my penetration skills concerning SSH and SMB. I hope this write-up proves useful for those looking to understand the process. Happy hacking!

**Expected:** o
...
o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/basic_pentesting_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/basic_pentesting_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
