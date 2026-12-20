---
id: challenge-walkthrough-c88b18
name: Walkthrough (688709)
description: 1,Recon Page check It seems like nothing here. ftp service In this place, we can use https://www.mdbopener.com/ to check the mdb file or use mdbtools to check it. Press the auth user and check the database Then we can get the certification admin” and “access4u@security” So let's continue to check the zip file and use the access4u@security as the password, we can successfully get the file Access Control.pst Like the database, there are many ways to get to this data. I’ll convert it to mbox format using readpst (apt install readpst): readpst Access\ Control.pst So I guess we can use security:4Cc
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [netcat, file, john]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-7557a1a36458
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

**Source:** `jesusgavancho-ctf11-7557a1a36458.json` (`TECH-111E106708FC7E89`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 21/tcp open ftp Microsoft ftpd | ftp-anon: Anonymous FTP login allowed (FTP code 230) |_Can't get directory listing: PASV failed: 425 Cannot open data connection. | ftp-syst: |_ SYST: Windows_NT 23/tcp open telnet? 80/tcp open http Microsoft IIS httpd 7.5 |_http-server-header: Microsoft-IIS/7.5 |_http-title: MegaCorp | http-methods: |_ Potentially risky methods: TRACE Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** But seems like nothing of web-contents

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** MS09-042: Vulnerability in Telnet could allow remote code execution

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: Then we can get 2 files backup.mdb Access Control.zip PS:in this place, must use binary mode For binary files like .mdb, this can lead to corrupted file contents. ASCII mode automatically converts line breaks (\n) to a platform-dependent format (such as \r\n on Windows), but this can corrupt the structure of binary files. To ensure that the file transfer was correct, re-download the file using binary mode. use status to check the mode and if you want to change into binary, just in the ftp shell command binary

### 5. Documented command 5

Run the documented command 5 and inspect its output.

```bash
file Access\ Control.pst
Access Control.pst: Microsoft Outlook email folder (>=2003)
```

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: Hi there, The password for the “security” account has been changed to 4Cc3ssC0ntr0ller. Please ensure this is passed on to your engineers. Regards, John

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
