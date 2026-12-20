# Super Spam

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-54560EBAAC02262B`
> Repository: Slowdeb/Tryhackme
> Original path: Super-Spam.md
> Source: https://github.com/Slowdeb/Tryhackme/blob/807db1d1d877ac045e0523a5e2aa5c4c3f273452/Super-Spam.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Public write-up for Super Spam.

## Concept

Reproduce the documented solution for Super Spam and recover the flag.

## Objective

Reproduce the documented solution for Super Spam and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, netcat, python, file, wireshark, hydra, dcode

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
nmap -sV -sC -p- superspam.thm -oN nmap.txt

-sV    →  Probe open ports to determine service
-sC    →  Scan using the default set of scripts
-p-    →  Scan all ports
-oN    →  Save the ouput of the scan in a file
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Adam_Admin
Donald_Dump
Lucy_Loser
Benjamin_Blogger

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** ftp target_ip port

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** aircrack-ng SamsNetwork.cap -w /usr/share/wordlists/rockyou.txt

-w → wordlist path

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
hydra -L users.txt -p xxxxxxxx superspam.thm http-post-form "/concrete5/index.php/login/authenticate/concrete:uName=^USER^&uPassword=^PASS^&ccm_token=1629024922%3A3e10e526c4bd44ec5ebeb20ca546d598:F=Invalid username or password" -V
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
chmod +x 777 donalddump
```

## Source

- Repository: `Slowdeb/Tryhackme`
- Path: `Super-Spam.md`
- Commit: `807db1d1d877ac045e0523a5e2aa5c4c3f273452`
- URL: https://github.com/Slowdeb/Tryhackme/blob/807db1d1d877ac045e0523a5e2aa5c4c3f273452/Super-Spam.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
