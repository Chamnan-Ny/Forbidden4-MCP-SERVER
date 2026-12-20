---
id: challenge-walkthrough-62dea6
name: Walkthrough (58dd88)
description: 1,Recon And also, we found this service is powered by HelpDeskZ We found some exploits for this service and we need to use poc to prove the exploits. So we need to get the upload file path to help us get the reverse shell after uploading the reverse shell. After upload the payload from http://help.htb/support/?v=submit_ticket&action=confirmation we can use the exploit script to find the payload file in the upload directory, and we just need to curl it to handle the reverse shell. Note: Due to timezones, the exploit might not work out of the box. This can be fixed by changing the local time to 
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [gobuster, curl, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-153a22360489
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

**Source:** `jesusgavancho-ctf11-153a22360489.json` (`TECH-E297EAACD66E4908`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.6 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 2048 e5:bb:4d:9c:de:af:6b:bf:ba:8c:22:7a:d8:d7:43:28 (RSA) | 256 d5:b0:10:50:74:86:a3:9f:c5:53:6f:3b:4a:24:61:19 (ECDSA) |_ 256 e2:1b:88:d3:76:21:d4:1e:38:15:4a:81:11:b7:99:07 (ED25519) 80/tcp open http Apache httpd 2.4.18 |_http-server-header: Apache/2.4.18 (Ubuntu) |_http-title: Did not follow redirect to http://help.htb/ 3000/tcp open http Node.js Express framework |_http-t

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
/support              (Status: 301) [Size: 306] [--> http://help.htb/support/]
/javascript           (Status: 301) [Size: 309] [--> http://help.htb/javascript/]
/server-status        (Status: 403) [Size: 296]
```

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: HelpDeskZ = v1.0.2 suffers from an unauthenticated shell upload vulnerability. The software in the default configuration allows upload for .php-Files ( !! ). I think the developers thought it was no risk, because the filenames get obfuscated when they are uploaded. However, there is a weakness in the rename function of the uploaded file controllers httpsgithub.comevolutionscriptHelpDeskZ-1.0tree006662bb856e126a38f2bb76df44a2e4e3d37350controllerssubmit_ticket_controller.php - Line 141 $filename = md5($_FILES['attachment']['name'].time())...$ext; So by guessing the time the file was uploaded, we can get RCE. Steps to reproduce httplocalhosthelpdeskzv=submit_ticket&action=displayForm Enter anything in the mandatory fields, attach your phpshell.php, solve the captcha and submit your ticket. Call this script with the base url of your HelpdeskZ-Installation and the name of the file you uploaded exploit.py httplocalhost

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
gobuster -u http://{target_ip}/support -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt -x php,txt
# /images (Status: 301)
# /index.php (Status: 200)
# /uploads (Status: 301)
# /css (Status: 301)
# /includes (Status: 301)
# /js (Status: 301)

gobuster -u http://{target_ip}/support/uploads -w /usr/share/dirbuster/wordlists/directory-list-2.3-medium.txt -x php,txt
# /index.php (Status: 302)
# /articles (Status: 301)
# /tickets (Status: 301)
```

### 5. Documented command 5

Run the documented command 5 and inspect its output. Documented artifact: { "errors": [ { "message": "Field \"user\" of type \"User\" must have a selection of subfields. Did you mean \"user { ... }\"?", "locations": [ { "line": 1, "column": 2 } ] } ] }

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: { "data": { "user": { "username": "helpme@helpme.com" } } }

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
