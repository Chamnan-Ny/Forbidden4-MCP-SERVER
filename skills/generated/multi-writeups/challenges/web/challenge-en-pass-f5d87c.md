---
id: challenge-en-pass-f5d87c
name: En Pass
description: Write-up for Tryhackme room En-Pass. Difficulty Level - Medium Nmap scan on machine IP website hosted on port 8001, lets do more enumeration on that running gobuster on website. when i further look into "/zip" directory, i keep getting word "sadman" looks like it rabbit hole. keep directory brute-force the web directory you eventually find this endpoint "/web/resources/infoseek/configure/key" which have SSH key. download the key, it is encrypted i use john to decrypt but no luck. so we move to reg.php which we saw earlier. looks like it need some data input I'm not developer don't have much un
category: web
triggers: [en pass, general, unknown, pass]
tools: [nmap, gobuster, burpsuite, python, file, john]
artifacts: [.yml]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: munazzir-tryhackme-writeup-935fc3d9dcb2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# En Pass

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `munazzir-tryhackme-writeup-935fc3d9dcb2.json` (`TECH-D3D1396045E1DF17`)
**Source validation:** `imported`

## When to use

- En Pass
- general
- Unknown

## Steps

### 1. Privilege Escalation

when we do basic enumeration we can see python script in "/opt" directory which run by root. when we look for the file in /tmp we can't find it. so run PSPY, find hidden proccess. it execute file and delete it, so we can create file with same name and set SUID to "/bin/bash". first create file and add our payload. save this file as any name, then we need to create loop which will replace original "file.yml" with our payload. wait some time or till you get error then exit. above command give root

**Expected:** !!python/object/apply:os.system ["chmod 4777 /bin/bash"] ... bash -p

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
