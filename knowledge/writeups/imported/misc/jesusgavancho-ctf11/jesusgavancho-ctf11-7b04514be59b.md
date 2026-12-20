# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-646B46E71A05A8EA`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Blunder/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Blunder/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1, Recon 80/tcp http Blunder | A blunder of interesting facts This so tricky, only one port is open. And by basically enumerate we find the /admin the login page. Check all of them, only the /admin would be useful for us, but others could not find anything. we have get the version of this http://{target_ip}/bl-kernel/css/bootstrap.min.css?version=3.9.2" From the http-title, we have known this is a Blunder CMS. So maybe we can find the default credit or guess some existed exploits. In the exploit-db. Bludit 3.9.2 - Authentication Bruteforce Mitigation Bypass We have known there must be a username admin as the default administrator. And even it could be exploited by Metasploit Bludit Directory Traversal Image File Upload Vulnerability There is a username fergus In this place, before we use rockyou.txt, we can make a wordlist. cewl http://{target_ip} > wordlist And we successfully get the

## Concept

1, Recon 80/tcp http Blunder | A blunder of interesting facts This so tricky, only one port is open. And by basically enumerate we find the /admin the login page. Check all of them, only the /admin would be useful for us, but others could not find anything. we have get the version of this http://{target_ip}/bl-kernel/css/bootstrap.min.css?version=3.9.2" From the http-title, we have known this is a Blunder CMS. So maybe we can find the default credit or guess some existed exploits. In the exploit-db. Bludit 3.9.2 - Authentication Bruteforce Mitigation Bypass We have known there must be a username admin as the default administrator. And even it could be exploited by Metasploit Bludit Directory Traversal Image File Upload Vulnerability There is a username fergus In this place, before we use rockyou.txt, we can make a wordlist. cewl http://{target_ip} > wordlist And we successfully get the

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
-Update the CMS
-Turn off FTP - DONE
-Remove old users - DONE
-Inform fergus that the new blog needs images - PENDING

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
"admin": {
        "nickname": "Admin",
        "firstName": "Administrator",
        "lastName": "",
        "role": "admin",
        "password": "bfcc887f62e36ea019e3295aafb8a3885966e265",
        "salt": "5dde2887e7aca",

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
"admin": {
        "nickname": "Hugo",
        "firstName": "Hugo",
        "lastName": "",
        "role": "User",
        "password": "faca404fd5c0a31cf1897b823c695c85cffeb98d",

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** hugo:x:1001:1001:Hugo,1337,07,08,09:/home/hugo:/bin/bash
temp:x:1002:1002:,,,:/home/temp:/bin/bash
shaun:x:1000:1000:blunder,,,:/home/shaun:/bin/bash

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
Matching Defaults entries for hugo on blunder:
    env_reset, mail_badpass,
    secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin

User hugo may run the following commands on blunder:
    (ALL, !root) /bin/bash

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
sudo --version
Sudo version 1.8.25p1
Sudoers policy plugin version 1.8.25p1
Sudoers file grammar version 46
Sudoers I/O plugin version 1.8.25p1

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Blunder/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Blunder/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
