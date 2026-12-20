---
id: challenge-walkthrough-3e7d83
name: Walkthrough (9a9878)
description: 1, Recon 80/tcp http Blunder | A blunder of interesting facts This so tricky, only one port is open. And by basically enumerate we find the /admin the login page. Check all of them, only the /admin would be useful for us, but others could not find anything. we have get the version of this http://{target_ip}/bl-kernel/css/bootstrap.min.css?version=3.9.2" From the http-title, we have known this is a Blunder CMS. So maybe we can find the default credit or guess some existed exploits. In the exploit-db. Bludit 3.9.2 - Authentication Bruteforce Mitigation Bypass We have known there must be a userna
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [file, git]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-7b04514be59b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-7b04514be59b.json` (`TECH-646B46E71A05A8EA`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: -Update the CMS -Turn off FTP - DONE -Remove old users - DONE -Inform fergus that the new blog needs images - PENDING

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: "admin": { "nickname": "Admin", "firstName": "Administrator", "lastName": "", "role": "admin", "password": "bfcc887f62e36ea019e3295aafb8a3885966e265", "salt": "5dde2887e7aca",

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: "admin": { "nickname": "Hugo", "firstName": "Hugo", "lastName": "", "role": "User", "password": "faca404fd5c0a31cf1897b823c695c85cffeb98d",

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** hugo:x:1001:1001:Hugo,1337,07,08,09:/home/hugo:/bin/bash temp:x:1002:1002:,,,:/home/temp:/bin/bash shaun:x:1000:1000:blunder,,,:/home/shaun:/bin/bash

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: Matching Defaults entries for hugo on blunder: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User hugo may run the following commands on blunder: (ALL, !root) /bin/bash

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: sudo --version Sudo version 1.8.25p1 Sudoers policy plugin version 1.8.25p1 Sudoers file grammar version 46 Sudoers I/O plugin version 1.8.25p1

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
