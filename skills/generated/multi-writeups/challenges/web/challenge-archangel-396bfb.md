---
id: challenge-archangel-396bfb
name: Archangel
description: write-up for Tryhackme room Archangel. Difficulty Level - Easy Start with nmap scan we will find hostname in website add it to "/etc/hosts" and enter hostname in browser and you will get different website. Run gobuster on that website. there is robots.txt file when we check the file notice some mentioned PHP file. there is button in that webpage when we click we notice it reading some file, it could read to LFI. we cant directly read PHP file so we need to convert it to base64 you can check Cheat Sheet here. after base64 decode we can view html view of the page. To read any files we need "/var
category: web
triggers: [archangel, lfi, unknown]
tools: [nmap, gobuster, netcat, file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: munazzir-tryhackme-writeup-8fc8ce4993c2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Archangel

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `munazzir-tryhackme-writeup-8fc8ce4993c2.json` (`TECH-EABDCDF76D9EA099`)
**Source validation:** `imported`

## When to use

- Archangel
- lfi
- Unknown

## Steps

### 1. Privileged Escalation

There is folder name "secret" and there is backup file with belong to root, when we run it we get error. if we able exploit the PATH with file name "cp" we can get to root. now need to HOME path to our current location. Finally Root. as usual Happy Hacking!!

```bash
export PATH=/home/archangel/secret/:$PATH
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
