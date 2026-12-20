---
id: challenge-walkthrough-5c5528
name: Walkthrough (cedda6)
description: 1,Recon Firstly, by checking the service of port 80, we found it was powered by WordPress 4.8 /wp-admin and /phpmyadmin would be our target.But we did not have any valid credits for both of them. And because of we have known the version of wordpress is 4.8.So we can check the versions of its plugins. Looking at the jar files, griefprevention is an open source plugin that is freely available. BlockyCore, however, appears to be created by the server administrator, as its title relates So we get the database credit root:8YsqfCTnvxAUeduzjNSXe22 Then we can use this credit to login to /phpMyAdmin p
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [hashcat, john]
artifacts: [.so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-8526dc0e06dc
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

**Source:** `jesusgavancho-ctf11-8526dc0e06dc.json` (`TECH-70744173C7AF2C74`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 21/tcp open ftp ProFTPD 1.3.5a 22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.2 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 2048 d6:2b:99:b4:d5:e7:53:ce:2b:fc:b5:d7:9d:79:fb:a2 (RSA) | 256 5d:7f:38:95:70:c9:be:ac:67:a0:1e:86:e7:97:84:03 (ECDSA) |_ 256 09:d5:c2:04:95:1a:90:ef:87:56:25:97:df:83:70:67 (ED25519) 80/tcp open http Apache httpd 2.4.18 |_http-title: Did not follow redirect to http://blocky.htb |_http-server-header: Apache/2.4.18 (Ubuntu) 8192/tcp closed sopho

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: .htaccess index.php javascript .hta .htpasswd phpmyadmin plugins server-status wiki wp-admin wp-includes wp-content xmlrpc.php

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: package com.myfirstplugin; public class BlockyCore { public String sqlHost = "localhost"; public String sqlUser = "root"; public String sqlPass = "8YsqfCTnvxAUeduzjNSXe22"; public void onServerStart() {} public void onServerStop() {} public void onPlayerJoin() { sendMessage("TODO get username", "Welcome to the BlockyCraft!!!!!!!"); } public void sendMessage(String username, String message) {} }

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: sudo -l Matching Defaults entries for notch on Blocky: env_reset, mail_badpass, secure_path=/usr/local/sbin\:/usr/local/bin\:/usr/sbin\:/usr/bin\:/sbin\:/bin\:/snap/bin User notch may run the following commands on Blocky: (ALL : ALL) ALL

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
