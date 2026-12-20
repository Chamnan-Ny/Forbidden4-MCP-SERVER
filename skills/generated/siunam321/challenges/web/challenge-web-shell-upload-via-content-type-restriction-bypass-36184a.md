---
id: challenge-web-shell-upload-via-content-type-restriction-bypass-36184a
name: Web shell upload via Content-Type restriction bypass
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web shell upload via Content-Type restriction bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [web shell upload via content-type restriction bypass, general, unknown, web, shell, upload, content-type, restriction, bypass]
tools: [burpsuite, curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-61667e1077fb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web shell upload via Content-Type restriction bypass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-61667e1077fb.json` (`TECH-4E8ABB4AB015E5FA`)
**Source validation:** `imported`

## When to use

- Web shell upload via Content-Type restriction bypass
- general
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In the previous lab, we found the image upload function is vulnerable. Let's upload a normal image file and intercept the request via Burp Suite: As you can see, we're sending a POST request to /my-account/avatar, and the Content-Type is image/jpeg. Let's forward that request: It said that the file has been uploaded. Next, we can try to upload a PHP web shell one liner, and intercept the request: Now, the Content-Type is changed to application/x-php. But notice w

### 2. Exploitation (command 2)

Home page: Login as user wiener: In the previous lab, we found the image upload function is vulnerable. Let's upload a normal image file and intercept the request via Burp Suite: As you can see, we're sending a POST request to /my-account/avatar, and the Content-Type is image/jpeg. Let's forward that request: It said that the file has been uploaded. Next, we can try to upload a PHP web shell one liner, and intercept the request: Now, the Content-Type is changed to application/x-php. But notice w Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-2] └─# curl https://0aae00cf048ad257c40c7f24001d009d.web-security-academy.net/files/avatars/webshell.php --get --data-urlencode "cmd=cat /home/carlos/secret" cn37DQhyNzu7Z80CzayF9giYekMXdTDC

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
