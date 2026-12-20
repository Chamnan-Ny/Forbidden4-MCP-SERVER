---
id: challenge-year-of-the-pig-write-up-66b78a
name: Year of the Pig | Write-up
description: > Source: https://muirlandoracle.co.uk/2020/08/22/year-of-the-pig-write-up/ * * * **TryHackMe Challenge Link:** <https://tryhackme.com/room/yearofthepig> * * * **Contents** 1 Enumeration 1.1 Website: 2 Website Admin 2.1 Mutations 2.2 Hashing 2.3 Bruteforce 2.4 Admin Console 3 Foothold 3.1 Marco 3.2 www-data 3.3 Curtis 4 Privilege Escalation * * * Year of the Pig follows [Year of the Fox](https://muirlandoracle.co.uk/2020/05/30/year-of-the-fox-write-up/) as the next in my series of New Year boxes. Whilst a fully original box, it is designed to serve as practice for a certain certification I may
category: web
triggers: [year of the pig write-up, tryhackme, web, year, pig, write-up]
tools: [curl]
artifacts: [.txt, .db]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-f07ddbd0e668
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Year of the Pig | Write-up

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-f07ddbd0e668.json` (`TECH-B217836DA330B546`)
**Source validation:** `imported`

## When to use

- Year of the Pig | Write-up
- TryHackMe
- web

## Steps

### 1. Enumeration

As always, let’s begin with a port scan. I have added my assigned IP for this box into my `/etc/hosts` file as “yotp.thm” — however, this is not necessary to complete the challenge. nmap -p- -vv <machine-ip> -oG initial-scan Starting Nmap 7.80 ( https://nmap.org ) at 2020-08-22 17:22 BST Initiating Ping Scan at 17:22 Scanning 10.10.103.72 [4 ports] Completed Ping Scan at 17:22, 0.07s elapsed (1 total hosts) Initiating SYN Stealth Scan at 17:22 Scanning yotp.thm (10.10.103.72) [65535 ports] Discovered open port 22/tcp on 10.10.103.72 Discovered open port 80/tcp on 10.10.103.72 Completed SYN Stealth Scan at 17:23, 41.42s elapsed (65535 total ports) Nmap scan report for yotp.thm (10.10.103.72)

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Website Admin

Rockyou will not work on this page — the password policy we saw earlier would see to that. Instead, let’s use [CeWL](https://digi.ninja/projects/cewl.php) to scrape the home page to see if we can find any memorable words for Marco: cewl http://<machine-ip>/ > initial-list Running CeWL on the web page As seen in the image, there are 168 words in the wordlist. Looking through, we can see that many of these are duplicates, and the first line can outright be deleted. By all means go through and delete unlikely words, however, this won’t make a huge amount of difference as the final bruteforce is very fast. We know from the password hint that each of these words will need two numbers and a specia

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Foothold

### Marco Logging in as marco over SSH, we immediately spot the first flag in his home directory: flag1.txt Having obtained the first flag, we then start to look for methods for privilege escalation. We have no sudo permissions, and linpeas doesn’t return anything. Looking manually in `/var/www` we see that marco’s membership of the `web-developers` group gives him edit access to any of the web files — except for the database: File permissions on `/var/www` total 36 drwxr-xr-x 3 www-data web-developers 4096 Aug 22 17:58 . drwxr-xr-x 13 root root 4096 Aug 22 00:02 .. -rw------- 1 www-data www-data 24576 Aug 22 17:58 admin.db drwxrwxr-x 7 www-data web-developers 4096 Aug 21 23:57 html To read

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. Privilege Escalation

Checking `sudo -l` we see that Curtis is allowed to execute `/usr/bin/sudoedit` as sudo, against certain files in `/var/www/html`. User curtis may run the following commands on year-of-the-pig: (ALL : ALL) /usr/bin/sudoedit /var/www/html/*/*/config.php Now, usually this wouldn’t be a problem, as sudoedit is _specifically_ designed to not be exploitable. Unfortunately, I recognise particular configuration. Checking the sudo version with `sudo --version` as being version 1.8.13 confirms that we are vulnerable to [CVE-2015-5602](https://www.exploit-db.com/exploits/37710) curtis@year-of-the-pig:~$ sudo --version Sudo version 1.8.13 Sudoers policy plugin version 1.8.13 Sudoers file grammar versio

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
