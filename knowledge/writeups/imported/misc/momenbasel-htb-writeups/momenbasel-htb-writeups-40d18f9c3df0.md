# IppSec HTB Video Index - Complete Reference

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70F74E43C7D2104A`
> Repository: momenbasel/htb-writeups
> Original path: ippsec-video-index.md
> Source: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/ippsec-video-index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Hack The Box
**Difficulty:** 

## Description

Start of nmap Adding academy to our host file, then taking a look at the web page Discovering a weird port (33060), attempting to enumerate it manually Discovering admin.php from our gobuster results Playing with having spaces in usernames, then seeing roleid in the parameter

## Concept

Introduction Start of nmap Discovering the internal.analysis.htb subdomain Talking about why I want to run FeroxBuster here and showing the menu so we can stop crawling non-interesting directories (ex: js, css, img) Discovering list.php in users and fuzzing parameters

## Objective

Reproduce the documented solution for IppSec HTB Video Index - Complete Reference and recover the flag.

## Prerequisites

- Building Ippsec's Parrot VM - How to Run the Playbook. Github Repo: https://github.com/ippsec/parrot-build This is a quick video just to show how to run my Ansible Playbook to build out my Parrot VM. Check out the Building Parrot Playlist to see how this all works, so you can customize things to your likin Configuring Burpsuite and Firefox via Ansible - Intro to Jinja2 and Ansible Introduction tal

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Noter - Cracking Flask Cookies and performing MySQL Raptor Exploit on Modern Distro RCE [Linux]
- StreamIO - Manually Enumerating MSSQL Databases, Attacking Active Directory, and LAPS [Windows]
- Nightmarev2 - Speed Run/Unintended Solutions [Linux]
- Scanned - Escaping and Exploiting Chroot Based Jails via Unprotected File Descriptor [Linux]

## Tools

nmap, gobuster, ffuf, feroxbuster, dirb, burpsuite, sqlmap, curl, wget, netcat, socat, python, pwntools, gdb, checksec, strings

## Phases

### exploitation: Noter - Cracking Flask Cookies and performing MySQL Raptor Exploit on Modern Distro RCE [Linux]

Start of nmap Registering an account Enumerating valid usernames based upon error message Using ffuf to match regex to enumerate valid usernames Poking at the web applicaiton trying IDOR/SSTI and failing

### exploitation: StreamIO - Manually Enumerating MSSQL Databases, Attacking Active Directory, and LAPS [Windows]

Start of nmap, discovering it is an Active Directory Server and hostnames in SSL Certificates Running Feroxbuster and then cancelling it from navigating into a few directories Examining the StreamIO Website Finding watch.stream.io/search.php and Fuzzing the search field with ffuf by sending special characters to identify odd behaviors

### exploitation: Nightmarev2  - Speed Run/Unintended Solutions [Linux]

Original Video with In-Depth Explanations of Intended Solution: https://youtu.be/frh-jYaUvrU End of intro, Start of nmap Playing with Second-Order Union Injection Dumping all users Converting SFTP Exploit from 64bit to 32bit

### exploitation: Scanned - Escaping and Exploiting Chroot Based Jails via Unprotected File Descriptor [Linux]

Start of nmap Using MSFVenom to upload a reverse shell to identify what the malware sandbox looks like Examining the source code of the sandbox Creating a program in C to see the size of an unsigned long Creating a program to replace the output of the trace program and exfil data via the return register on the webapp

### analysis: Analysis

Introduction Start of nmap Discovering the internal.analysis.htb subdomain Talking about why I want to run FeroxBuster here and showing the menu so we can stop crawling non-interesting directories (ex: js, css, img) Discovering list.php in users and fuzzing parameters

**Expected:** showing the menu so we can stop crawling non-interesting directories (ex: js, css, img) Discovering list.

### analysis: Log Analysis and Chainsaw Rule Creation - HTB Sherlocks - CrownJewel2

Introduction Going over the Scenario Running Chainsaw Hunt to get an idea of whats in the log files, seeing a Volume Shadow Copy Mount Running Hayabusa which is another tool that can analyze evtx files, it does a better job out of the box of showing malicious things Question 1: Looking at service start times to find when the latest time a Volume Shadow Copy started

### exploitation: Post IR Investigation - MoveIT Exploit - HTB Sherlocks - I Like To

Introduction Going over the questions Examing the forensic acquisition files Dumping the SAM Database to get hashes of the local accounts Running MFTECmd to convert the MFT (Master File Table) Dump to a JSON and CSV

## Source

- Repository: `momenbasel/htb-writeups`
- Path: `ippsec-video-index.md`
- Commit: `a3a1efa73e3a935bc423941ac622fde48475b6c6`
- URL: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/ippsec-video-index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
