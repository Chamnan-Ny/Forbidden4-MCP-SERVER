---
id: challenge-pickle-rick-cd1fa3
name: Pickle Rick
description: I wish I had guessed on my own the password from robots.txt, but aside from that this was all trivial.
category: web
triggers: [pickle rick, general, tryhackme, pickle, rick]
tools: [nmap, dirb, nikto, file, hydra]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-5f250f02ee16
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Pickle Rick

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-5f250f02ee16.json` (`TECH-BFAF5BAC7273CD6F`)
**Source validation:** `imported`

## When to use

- Pickle Rick
- general
- TryHackMe

## Steps

### 1. website at :80

Contains a short bit of text outlining the scenario. The html source contains: Nikto reveals its running apache and that /login.php exists. dirb additionally showed robots.txt and a browsable assets folder. The latter showed nothing of note, but the former contained the text: Wubbalubbadubdub. This worked as a password on the login form, providing access to portal.php. I didn't guess this myself unfortunately: got distracted running hydra, which wasn't working. Stupid CTF logic. Documented artifact:

**Expected:** reveals its running apache and that /login.

### 2. portal cmd interface

Portal.php presented a page with a number of tabs, all of which said access denied except for the REAL rick. The only tab accessible, the default, allowed me to execute commands in a shell-like way. ls -lA revealed: I tried cat, but got Command disabled to make it hard for future PICKLEEEE RICCCKKKK. pwd revealed the path was /var/www/html, whoami revealed I was acting as www-data and ls -lA /var/www revealed the web dir was owned by root, so I could not write any files into it. No simple web sh

**Expected:** total 32 -rwxr-xr-x 1 ubuntu ubuntu 17 Feb 10 2019 Sup3rS3cretPickl3Ingred.txt drwxrwxr-x 2 ubuntu ubuntu 4096 Feb 10 2019 assets -rwxr-xr-x 1 ubuntu ubuntu 54 Feb 10 2019 clue.txt -rwxr-xr-x 1 ubuntu ubuntu 1105 Feb 10 2019 denied.php -rwxrwxrwx 1 ubuntu ubuntu 1062 Feb 10 2019 index.html -rwxr-xr-x 1 ubuntu ubuntu 1438 Feb 10 2019 login.php -rwxr-xr-x 1 ubuntu ubuntu 2044 Feb 10 2019 portal.php -rwxr-xr-x 1 ubuntu ubuntu 17 Feb 10 2019 robots.txt

### 3. sudo and finish

I tried doing a search for suid bits, but it didn't seem to work. On a whim I ran sudo -l and to my surprise found: Easy. sudo ls -lA /root revealed: And then sudo dd count=200 bs=1 if=/root/3rd.txt revealed 3rd ingredients: fleeb juice Documented artifact: Matching Defaults entries for www-data on ip-10-10-17-154.eu-west-1.compute.internal: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User www-data may run the following commands on ip-10-10-17-154.eu-west-1.compute.internal: (ALL) NOPASSWD: ALL

**Expected:** total 20 -rw-r--r-- 1 root root 3106 Oct 22 2015 .bashrc -rw-r--r-- 1 root root 148 Aug 17 2015 .profile drwx------ 2 root root 4096 Feb 10 2019 .ssh -rw-r--r-- 1 root root 29 Feb 10 2019 3rd.txt drwxr-xr-x 3 root root 4096 Feb 10 2019 snap

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
