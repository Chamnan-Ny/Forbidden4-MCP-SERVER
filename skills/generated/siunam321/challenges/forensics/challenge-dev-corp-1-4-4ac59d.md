---
id: challenge-dev-corp-1-4-4ac59d
name: dev.corp 1/4
description: 258 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: forensics
triggers: [dev.corp 1 4, general, heroctf v 5, dev.corp]
tools: [file, git]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-23ad9b1bec9d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# dev.corp 1/4

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-23ad9b1bec9d.json` (`TECH-DB8D09A530D3AC36`)
**Source validation:** `imported`

## When to use

- dev.corp 1/4
- general
- HeroCTF V 5

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's a webserver access log. In the company's infrastructure's diagram, we can see that it has a Gitlab service: Hmm... Let's search for git in the access.log: Right off the bat, we see something weird. Someone sent 4 requests to /shell and /.git. However, those requests response a 404 Not Found HTTP status. Let's move on! Then, I found the /.git requests again. But this time, it responses a 200 OK HTTP status. Also, there's a very sussy GET request in

```bash
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Forensic/dev-corp-1-4)-[2023.05.13|15:17:07(HKT)]
└> file access.log
access.log: ASCII text, with very long lines (455)
┌[siunam♥earth]-(~/ctf/HeroCTF-v5/Forensic/dev-corp-1-4)-[2023.05.13|15:17:09(HKT)]
└> wc -l access.log
1856 access.log
```

**Expected:** we see something weird.

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's a webserver access log. In the company's infrastructure's diagram, we can see that it has a Gitlab service: Hmm... Let's search for git in the access.log: Right off the bat, we see something weird. Someone sent 4 requests to /shell and /.git. However, those requests response a 404 Not Found HTTP status. Let's move on! Then, I found the /.git requests again. But this time, it responses a 200 OK HTTP status. Also, there's a very sussy GET request in Documented artifact: internalproxy.devcorp.local - - [02/May/2023:13:12:29 +0000] "GET //wp-admin/admin-ajax.php?action=duplicator_download&file=../../../../../../../../../etc/passwd HTTP/1.1" 200 2240 "-" "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:104.0) Gecko/20100101 Firefox/104.0"

**Expected:** we see something weird.

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
