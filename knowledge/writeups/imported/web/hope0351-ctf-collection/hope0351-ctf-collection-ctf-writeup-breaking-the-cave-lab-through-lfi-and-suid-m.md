# CTF Writeup: Breaking the Cave Lab through LFI and SUID Misconfigurations

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0DA667E82632EDA6`
> Repository: Hope0351/CTF-collection
> Original path: 02-web/writeups/medium/ctf-writeup-breaking-the-cave-lab-through-lfi-and-suid-misconfigurations-54fb132.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/02-web/writeups/medium/ctf-writeup-breaking-the-cave-lab-through-lfi-and-suid-misconfigurations-54fb132.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** Unknown
**Difficulty:** 

## Description

CTF Writeup: Breaking the Cave Lab through LFI and SUID Misconfigurations Ankush Prasad Sah · Just now [ ](/web/20260110070303/)

## Concept

Reproduce the documented solution for CTF Writeup: Breaking the Cave Lab through LFI and SUID Misconfigurations and recover the flag.

## Objective

Reproduce the documented solution for CTF Writeup: Breaking the Cave Lab through LFI and SUID Misconfigurations and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- 1. Reconnaissance
- 2. Initial Access: Exploiting File Upload & LFI
- 3. Post-Exploitation & User Flag
- Step 1: Exploiting the SUID Binary

## Tools

nmap, wget, netcat, python, file

## Phases

### recon: 1. Reconnaissance

The engagement began with an Nmap scan to identify open ports and services on the target IP {target_ip}. Port 22/tcp: SSH (Secure Shell) Port 80/tcp: HTTP (Web Server)

### exploitation: 2. Initial Access: Exploiting File Upload & LFI

The web application was found to have an Unrestricted File Upload vulnerability. To gain access, a PentestMonkey PHP reverse shell was utilized. Bypass: The shell was renamed with a .jpg extension to bypass basic file type filters. LFI Trigger: The uploaded file was executed by exploiting a Local File Inclusion (LFI) vulnerability via deep path traversal in the page parameter: http:///?page=....\/....\/....\/....\/....\/....\/....\/....\/....\/....\/....\/....\/....\/....\/....\/....\/....\/....

### flag_recovery: 3. Post-Exploitation & User Flag

Upon gaining access as www-data, the shell was stabilized using Python to provide a full TTY. Command: python3 -c 'import pty; pty.spawn("/bin/bash")'

### privilege_escalation: Step 1: Exploiting the SUID Binary

By navigating to the /home/bruce directory, the SUID version of wget was leveraged to bypass restricted access. Navigation: Moved to the home directory: cd /home/bruce. Privilege Trigger: Executed the following command to exploit the wget environment: ./usr/bin/wget --use-askpass=$TF 0

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `02-web/writeups/medium/ctf-writeup-breaking-the-cave-lab-through-lfi-and-suid-misconfigurations-54fb132.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/02-web/writeups/medium/ctf-writeup-breaking-the-cave-lab-through-lfi-and-suid-misconfigurations-54fb132.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
