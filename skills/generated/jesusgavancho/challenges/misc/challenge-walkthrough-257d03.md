---
id: challenge-walkthrough-257d03
name: Walkthrough (a8248c)
description: 1,Recon Then we firstly check the index page. We found Elastix - Login page Let's dirb and enumerate all the web-content: In this place, /admin would be our target. When we check it, it would be a pop-up authentication window is displayed, asking for authentication, if we do not pass the auth, it would redirect to the url https://{target_ip}/admin/config.php Then we can get the version of freepbx FreePBX {target_ip} We can search the exploit of it and check the vulner. Thus we found it from exploit-db FreePBX 2.10.0 / Elastix 2.2.0 - Remote Code Execution It's a RCE, good news for us and we ca
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [nmap, dirb, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-ceb9f7e7936f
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

**Source:** `jesusgavancho-ctf11-ceb9f7e7936f.json` (`TECH-F5693676017BED57`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 4.3 (protocol 2.0) | ssh-hostkey: | 1024 ad:ee:5a:bb:69:37:fb:27:af:b8:30:72:a0:f9:6f:53 (DSA) |_ 2048 bc:c6:73:59:13:a1:8a:4b:55:07:50:f6:65:1d:6d:0d (RSA) 25/tcp open smtp Postfix smtpd |_smtp-commands: beep.localdomain, PIPELINING, SIZE 10240000, VRFY, ETRN, ENHANCEDSTATUSCODES, 8BITMIME, DSN 80/tcp open http Apache httpd 2.2.3 |_http-title: Did not follow redirect to https://{target_ip}/ |_http-server-header: Apache/2.2.3 (CentOS) 110/tcp op

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Elastix is ​​an open source IP communication platform that focuses on VoIP (Internet phone), unified communications (Unified Communications) and call center solutions. It integrates a variety of communication tools to help enterprises build a complete communication system, usually used for telephone systems of small to medium-sized enterprises.

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: asterisk:x:100:101:Asterisk VoIP PBX:/var/lib/asterisk:/bin/bash spamfilter:x:500:500::/home/spamfilter:/bin/bash fanis:x:501:501::/home/fanis:/bin/bash mysql:x:27:27:MySQL Server:/var/lib/mysql:/bin/bash

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: User asterisk may run the following commands on this host: (root) NOPASSWD: /sbin/shutdown (root) NOPASSWD: /usr/bin/nmap (root) NOPASSWD: /usr/bin/yum (root) NOPASSWD: /bin/touch (root) NOPASSWD: /bin/chmod (root) NOPASSWD: /bin/chown (root) NOPASSWD: /sbin/service (root) NOPASSWD: /sbin/init (root) NOPASSWD: /usr/sbin/postmap (root) NOPASSWD: /usr/sbin/postfix (root) NOPASSWD: /usr/sbin/saslpasswd2 (root) NOPASSWD: /usr/sbin/hardware_detector (root) NOPASSWD: /sbin/chkconfig (root) NOPASSWD: /usr/sbin/elastix-helper

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: The interactive mode, available on versions 2.02 to 5.21, can be used to execute shell commands. sudo nmap --interactive nmap> !sh

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
