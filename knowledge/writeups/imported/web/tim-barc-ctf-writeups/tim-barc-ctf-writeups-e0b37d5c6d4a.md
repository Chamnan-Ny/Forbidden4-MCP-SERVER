# CTF Write-Up: ToolsRus

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A405F533657C353E`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/toolsrus_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/toolsrus_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH), 80 (HTTP), 1234 (HTTP) and 8009

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH), 80 (HTTP), 1234 (HTTP) and 8009

## Objective

Reproduce the documented solution for CTF Write-Up: ToolsRus and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Enumeration
- 5. Exploiting the Machine

## Tools

nmap, gobuster, nikto, file, hydra

## Phases

### enumeration: 1. Enumeration

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results: Ports: 22 (SSH), 80 (HTTP), 1234 (HTTP) and 8009

**Expected:** o

### exploitation: 5. Exploiting the Machine

Our next step is to somehow exploit the machine to gain a shell, luckily for me, I have done challenges in the past that involve exploiting Tomcat and as this is such an outdated version there are many vulnerabilities: We can use Metasploit to exploit this vulnerability. First start Metasploit: We want to use the 6 th one, aka the tomcat_mger_upload. So, enter ‘use 6’: Enter ‘show options’ to see all the required parameters: Now all we need to do is enter run. If this works for you, that’s great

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
- Path: `writeups/toolsrus_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/toolsrus_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
