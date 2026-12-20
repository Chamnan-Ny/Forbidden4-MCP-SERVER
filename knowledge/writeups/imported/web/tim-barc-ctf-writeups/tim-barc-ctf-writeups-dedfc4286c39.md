# CTF Write-Up: Agent Sudo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D054A15E908F5A64`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/agent_sudo_writeup.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/agent_sudo_writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results:

## Concept

First, I conducted an Nmap scan to identify open ports, service versions, and any common vulnerabilities or weaknesses for which the default scrip scan identifies. Here is the Nmap command that was used: Scan results:

## Objective

Reproduce the documented solution for CTF Write-Up: Agent Sudo and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 7. Privilege Escalation
- CVE-2019-14287

## Tools

nmap, curl, file, binwalk, steghide, john, hydra, autopsy

## Phases

### privilege_escalation: 7. Privilege Escalation

The goal now is to escalate to root: If we search for this command followed by ‘exploit’ we can find a working exploit on exploit-db: Let’s download this exploit and use scp to send it over to the ssh server: You can see the file is now in james’ home directory: Let’s now run the exploit, you simply need to enter your current username: We can see that the exploit worked, and we now have root privileges. Let’s fine the root flag: Questions Answered: 1. How many open ports? 3 2. How you redirect y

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

### analysis: CVE-2019-14287

12. What is the root flag? <REDACTED_HASH> 13. Who is Agent R? DesKel This CTF was a great exercise to test my basic penetration testing skills. I hope this write-up proves useful for those looking to understand the process. Feel free to reach out to me if you need help with this CTF or have any feedback. Happy hacking!

**Expected:** o
...
o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/agent_sudo_writeup.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/agent_sudo_writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
