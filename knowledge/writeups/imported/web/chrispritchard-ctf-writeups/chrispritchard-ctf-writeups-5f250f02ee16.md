# Pickle Rick

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFAF5BAC7273CD6F`
> Repository: ChrisPritchard/ctf-writeups
> Original path: tryhackme-rooms/picklerick.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/picklerick.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** TryHackMe
**Difficulty:** 

## Description

I wish I had guessed on my own the password from robots.txt, but aside from that this was all trivial.

## Concept

I wish I had guessed on my own the password from robots.txt, but aside from that this was all trivial.

## Objective

Reproduce the documented solution for Pickle Rick and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- website at :80
- portal cmd interface
- sudo and finish

## Tools

nmap, dirb, nikto, file, hydra

## Phases

### analysis: website at :80

Contains a short bit of text outlining the scenario. The html source contains: Nikto reveals its running apache and that /login.php exists. dirb additionally showed robots.txt and a browsable assets folder. The latter showed nothing of note, but the former contained the text: Wubbalubbadubdub. This worked as a password on the login form, providing access to portal.php. I didn't guess this myself unfortunately: got distracted running hydra, which wasn't working. Stupid CTF logic.

Documented artifact:

**Expected:** reveals its running apache and that /login.

### analysis: portal cmd interface

Portal.php presented a page with a number of tabs, all of which said access denied except for the REAL rick. The only tab accessible, the default, allowed me to execute commands in a shell-like way. ls -lA revealed: I tried cat, but got Command disabled to make it hard for future PICKLEEEE RICCCKKKK. pwd revealed the path was /var/www/html, whoami revealed I was acting as www-data and ls -lA /var/www revealed the web dir was owned by root, so I could not write any files into it. No simple web sh

**Expected:** total 32
-rwxr-xr-x 1 ubuntu ubuntu   17 Feb 10  2019 Sup3rS3cretPickl3Ingred.txt
drwxrwxr-x 2 ubuntu ubuntu 4096 Feb 10  2019 assets
-rwxr-xr-x 1 ubuntu ubuntu   54 Feb 10  2019 clue.txt
-rwxr-xr-x 1 ubuntu ubuntu 1105 Feb 10  2019 denied.php
-rwxrwxrwx 1 ubuntu ubuntu 1062 Feb 10  2019 index.html
-rwxr-xr-x 1 ubuntu ubuntu 1438 Feb 10  2019 login.php
-rwxr-xr-x 1 ubuntu ubuntu 2044 Feb 10  2019 portal.php
-rwxr-xr-x 1 ubuntu ubuntu   17 Feb 10  2019 robots.txt

### privilege_escalation: sudo and finish

I tried doing a search for suid bits, but it didn't seem to work. On a whim I ran sudo -l and to my surprise found: Easy. sudo ls -lA /root revealed: And then sudo dd count=200 bs=1 if=/root/3rd.txt revealed 3rd ingredients: fleeb juice

Documented artifact:
Matching Defaults entries for www-data on ip-10-10-17-154.eu-west-1.compute.internal:
    env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin

User www-data may run the following commands on ip-10-10-17-154.eu-west-1.compute.internal:
    (ALL) NOPASSWD: ALL

**Expected:** total 20
-rw-r--r-- 1 root root 3106 Oct 22  2015 .bashrc
-rw-r--r-- 1 root root  148 Aug 17  2015 .profile
drwx------ 2 root root 4096 Feb 10  2019 .ssh
-rw-r--r-- 1 root root   29 Feb 10  2019 3rd.txt
drwxr-xr-x 3 root root 4096 Feb 10  2019 snap

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `tryhackme-rooms/picklerick.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/tryhackme-rooms/picklerick.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
