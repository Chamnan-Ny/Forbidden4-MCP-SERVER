# CTF Write-Up: IDE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3316149CE434BE92`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/ide_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/ide_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), 80, and 62337 (http)

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), 80, and 62337 (http)

## Objective

Reproduce the documented solution for CTF Write-Up: IDE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Enumeration
- 5. Shell Access and Privilege Escalation

## Tools

nmap, netcat, python, file, john

## Phases

### enumeration: 1. Enumeration

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 21 (FTP), 22 (SSH), 80, and 62337 (http)

**Expected:** o

### privilege_escalation: 5. Shell Access and Privilege Escalation

With a shell on the machine like seen below, I inspected the ‘bash_history’ file and found an attempt to connect to MySQL. However, MySQL is not running on the machine. Recall, we discovered that SSH was open on the target machine, so let’s try the MySQL credentials on ssh: This worked, we can now view the user.txt file: To escalate privileges to root, I leveraged the ability to restart the vsftpd service as root. By uploading a reverse shell script to the ‘vsftpd.service’ file located in /lib/s

**Expected:** o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/ide_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/ide_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
