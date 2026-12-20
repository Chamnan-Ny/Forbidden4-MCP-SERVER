---
id: challenge-remote-code-execution-via-web-shell-upload-1f4207
name: Remote code execution via web shell upload
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Remote code execution via web shell upload! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [remote code execution via web shell upload, file_upload, unknown, remote, code, execution, web, shell, upload]
tools: [burpsuite, curl, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-a02d3daf0cd7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Remote code execution via web shell upload

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a02d3daf0cd7.json` (`TECH-27AE8CC538DCD98F`)
**Source validation:** `imported`

## When to use

- Remote code execution via web shell upload
- file_upload
- Unknown

## Steps

### 1. Exploitation

Home page: Login as user wiener: In the lab's background, it said: This lab contains a vulnerable image upload function. It doesn't perform any validation on the files users upload before storing them on the server's filesystem. Now, If the application doesn't do any validation on user's file upload, an attack could upload a web shell to the web server's filesystem! But before we do that, let's upload a normal file, and intercept the request via Burp Suite: As you can see, when we clicked the Up

### 2. Exploitation (command 2)

Home page: Login as user wiener: In the lab's background, it said: This lab contains a vulnerable image upload function. It doesn't perform any validation on the files users upload before storing them on the server's filesystem. Now, If the application doesn't do any validation on user's file upload, an attack could upload a web shell to the web server's filesystem! But before we do that, let's upload a normal file, and intercept the request via Burp Suite: As you can see, when we clicked the Up Documented artifact: ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-1] └─# curl https://0af000a203c4eff4c8e0246f00830085.web-security-academy.net/files/avatars/webshell.php --get --data-urlencode "cmd=cat /home/carlos/secret" yD3sebCja8SUTL8vy9XAIeKVHT5eWoc1

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
