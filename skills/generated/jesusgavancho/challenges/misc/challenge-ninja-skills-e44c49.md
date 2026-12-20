---
id: challenge-ninja-skills-e44c49
name: Ninja Skills
description: (If you prefer to SSH into the machine, use the credentials new-user as the username and password) Answer the questions about the following files: 8V2L bny0 c4ZX D8B3 FHl1 oiMO PFbD rmfX SRSq uqyw v2Vb X1Uy The aim is to answer the questions as efficiently as possible. D8B3 v2Vb* Which of these files contain an IP address? regex oiMO* Which file has the SHA1 hash of 9d54da7584015647ba052173b84d45e8007eba94 c4ZX* Which file contains 230 lines? bny0* (maybe this because ) Which file's owner has an ID of 502? X1Uy* Which file is executable by everyone? 8V2L* -rwxrwxr-x [[LazyAdmin]]
category: misc
triggers: [ninja skills, scripting, unknown, ninja, skills]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-86f868d77854
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Ninja Skills

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-86f868d77854.json` (`TECH-C3B56B9227B1A976`)
**Source validation:** `imported`

## When to use

- Ninja Skills
- scripting
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ┌──(kali㉿kali)-[~/Downloads] └─$ ssh new-user@{target_ip} new-user@{target_ip}'s password=<REDACTED_SECRET> failed login: Sun Sep 18 17:36:05 UTC 2022 from ip-10-18-1-77.eu-west-1.compute.internal on ssh:notty There were 2 failed login attempts since the last successful login. Last login: Wed Oct 23 22:13:05 2019 from ip-10-10-231-194.eu-west-1.compute.internal ████████╗██████╗ ██╗ ██╗██╗ ██╗ █████╗ ██████╗██╗ ██╗███╗ ███╗███████╗ ╚══██╔══╝██╔══██╗╚██╗ ██╔╝██║ ██║██╔══██╗██╔════╝██║ ██╔╝████╗ ██

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [new-user@ip-10-10-223-25 /]$ ls -lah /etc/8V2L -rwxrwxr-x 1 new-user new-user 14K Oct 23 2019 /etc/8V2L [new-user@ip-10-10-223-25 /]$ ls -lah /mnt/c4ZX -rw-rw-r-- 1 new-user new-user 14K Oct 23 2019 /mnt/c4ZX [new-user@ip-10-10-223-25 /]$ ls -lah /mnt/D8B2 ls: cannot access /mnt/D8B2: No such file or directory [new-user@ip-10-10-223-25 /]$ ls -lah /mnt/D8B3 -rw-rw-r-- 1 new-user best-group 14K Oct 23 2019 /mnt/D8B3 [new-user@ip-10-10-223-25 /]$ ls -lah /var/FHl1 -rw-rw-r-- 1 new-user new-user 1

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** [new-user@ip-10-10-223-25 /]$ find / -type f \( -name 8V2L -o -name bny0 -o -name c4ZX -o -name D8B3 -o -name FHl1 -o -name oiMO -o -name PFbD -o -name rmfX -o -name SRSq -o -name uqyw -o -name v2Vb -o -name X1Uy \) -exec grep -E -o "([0-9]{1,3}[\.]){3}[0-9]{1,3}" * {} \; 2>/dev/null /opt/oiMO:{target_ip}

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** [new-user@ip-10-10-223-25 /]$ find / -type f \( -name 8V2L -o -name bny0 -o -name c4ZX -o -name D8B3 -o -name FHl1 -o -name oiMO -o -name PFbD -o -name rmfX -o -name SRSq -o -name uqyw -o -name v2Vb -o -name X1Uy \) -exec sha1sum {} \; 2>/dev/null2c8de970ff0701c8fd6c55db8a5315e5615a9575 /mnt/D8B3 9d54da7584015647ba052173b84d45e8007eba94 /mnt/c4ZX d5a35473a856ea30bfec5bf67b8b6e1fe96475b3 /var/FHl1 57226b5f4f1d5ca128f606581d7ca9bd6c45ca13 /var/log/uqyw 256933c34f1b42522298282ce5df3642be9a2dc9 /opt

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** [new-user@ip-10-10-223-25 /]$ find / -type f \( -name 8V2L -o -name bny0 -o -name c4ZX -o -name D8B3 -o -name FHl1 -o -name oiMO -o -name PFbD -o -name rmfX -o -name SRSq -o -name uqyw -o -name v2Vb -o -name X1Uy \) -exec wc -l {} \; 2>/dev/null 209 /mnt/D8B3 209 /mnt/c4ZX 209 /var/FHl1 209 /var/log/uqyw 209 /opt/PFbD 209 /opt/oiMO 209 /media/rmfX 209 /etc/8V2L 209 /etc/ssh/SRSq 209 /home/v2Vb 209 /X1Uy

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** [new-user@ip-10-10-223-25 /]$ find / -type f \( -name 8V2L -o -name bny0 -o -name c4ZX -o -name D8B3 -o -name FHl1 -o -name oiMO -o -name PFbD -o -name rmfX -o -name SRSq -o -name uqyw -o -name v2Vb -o -name X1Uy \) -exec ls -l {} \; 2>/dev/null -rw-rw-r-- 1 new-user best-group 13545 Oct 23 2019 /mnt/D8B3 -rw-rw-r-- 1 new-user new-user 13545 Oct 23 2019 /mnt/c4ZX -rw-rw-r-- 1 new-user new-user 13545 Oct 23 2019 /var/FHl1 -rw-rw-r-- 1 new-user new-user 13545 Oct 23 2019 /var/log/uqyw -rw-rw-r-- 1

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
