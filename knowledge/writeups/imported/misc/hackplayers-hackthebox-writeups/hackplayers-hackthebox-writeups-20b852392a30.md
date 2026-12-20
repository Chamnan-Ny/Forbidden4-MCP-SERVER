# Obscurity - Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B8D1E14490DF912`
> Repository: Hackplayers/hackthebox-writeups
> Original path: machines/Obscurity/obscurity-HTB-WU-noraj.pdf
> Source: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Obscurity/obscurity-HTB-WU-noraj.pdf
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

: https://rawsec.ml/en/hackthebox-obscurity-write-up/

## Concept

: https://rawsec.ml/en/hackthebox-obscurity-write-up/

## Objective

Reproduce the documented solution for Obscurity - Write-up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2.1 Overview
- : RCE
- 2.4 Web application enumeration
- TL;DR

## Tools

nmap, dirb, burpsuite, netcat, python, file

## Phases

### analysis: 2.1 Overview

• : nmap 22, 8080 Network Enumeration • : hints Web application discovery • : Web application enumeration •

**Expected:** /../SuperSecureServer.py

### exploitation: : RCE

Web application exploitation • : XORing System Elevation of Privilege: www-data to robert • : command execution System Elevation of Privilege: robert to root

**Expected:** SuperSecureCrypt.py
...
BetterSSH.py

### enumeration: 2.4 Web application enumeration

:

**Expected:** /../SuperSecureServer.py

### analysis: TL;DR

Let’s try to find the secret development directory: → , Nothing with , dirsearch’s or dirb’s default wordlist nor with burp pro wordlist. In fact it was requiring guessing, because they hinted it was a custom web server you have to think it is vulnerable to vulnerabilities real web server are not vulnerable to. The path was . I don’t understand why so much people are saying on the forum that this step is nice... In real life a web application can be vulnerable to path traversal but not the web s

**Expected:** $ dirsearch -u http://{target_ip}:8080/ -e py -w
~/CTF/tools/SecLists/Discovery/Web-Content/raft-large-directories.txt
...
raft-large-files.txt
...
directory - long
...
/../SuperSecureServer.py
...
/XXXX/
...
/XXXX/validpage.txt
...
SuperSecureServer.py
...
$ wfuzz -w ~/dict.txt http://{target_ip}:8080/FUZZ/SuperSecureServer.py
...
/../
...
/develop/

### privilege_escalation: 2.6 System Elevation of Privilege: www-data to robert

: XORing

**Expected:** SuperSecureCrypt.py

### privilege_escalation: 2.7 System Elevation of Privilege: robert to root

: command execution

**Expected:** BetterSSH.py

## Source

- Repository: `Hackplayers/hackthebox-writeups`
- Path: `machines/Obscurity/obscurity-HTB-WU-noraj.pdf`
- Commit: `6c1bba2965dc180fdb7d2287ff8e48780c565aa4`
- URL: https://github.com/Hackplayers/hackthebox-writeups/blob/6c1bba2965dc180fdb7d2287ff8e48780c565aa4/machines/Obscurity/obscurity-HTB-WU-noraj.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
