---
id: challenge-all-inclusive-0b8db0
name: All Inclusive
description: Overall difficulty for me: Very easy In this challenge, we can start a docker instance:
category: web
triggers: [all inclusive, lfi, guidepoint security oct 27 2022, all, inclusive]
tools: [gobuster, dirb, file, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-7c430c2ed9c6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# All Inclusive

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7c430c2ed9c6.json` (`TECH-E2C4928630DB3C74`)
**Source validation:** `imported`

## When to use

- All Inclusive
- lfi
- GuidePoint Security Oct 27 2022

## Steps

### 1. Find the flag

Home page: View-Source: Hmm... We're missing a GET parameter: SPOT? Let's provide that in the index.php. Oh! We can include files! Let's use base64 PHP wrapper to find the source code of index.php! Copy and decode that: index.php: Nothing weird in here... Hmm... Let's enumerat hidden PHP file via gobuster: Found flag.php!! Let's use that Local File Inclusion (LFI) vulnerablilty to get the flag! Documented artifact: ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/All-Inclusive] └─# subl index.b64 ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/All-Inclusive] └─# cat index.b64 | base64 -d > index.php

**Expected:** ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/All-Inclusive] └─# gobuster dir -u http://{target_ip}:59529/ -w /usr/share/wordlists/dirb/common.txt -t 100 -x php [...] /flag.php (Status: 403) [Size: 281] [...]

### 2. Find the flag (command 2)

Home page: View-Source: Hmm... We're missing a GET parameter: SPOT? Let's provide that in the index.php. Oh! We can include files! Let's use base64 PHP wrapper to find the source code of index.php! Copy and decode that: index.php: Nothing weird in here... Hmm... Let's enumerat hidden PHP file via gobuster: Found flag.php!! Let's use that Local File Inclusion (LFI) vulnerablilty to get the flag!

```bash
";
}
?>
```

**Expected:** ┌──(root🌸siunam)-[~/ctf/GuidePoint-Security-Oct27-2022/Web/All-Inclusive] └─# gobuster dir -u http://{target_ip}:59529/ -w /usr/share/wordlists/dirb/common.txt -t 100 -x php [...] /flag.php (Status: 403) [Size: 281] [...]

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
