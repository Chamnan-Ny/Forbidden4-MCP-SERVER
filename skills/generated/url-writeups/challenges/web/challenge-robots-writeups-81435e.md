---
id: challenge-robots-writeups-81435e
name: Robots | Writeups
description: We start with an Nmap scan and find three open ports. On port 22 we have SSH and on port 80 and 9000 we have web servers. We get the robots.txt entries directly from the default script scan. We have some interesting directories from the robots.txt: We visit the index page of the site on port 80, but only get a Forbidden. On port 9000 we only have the Apache2 default page in front of us. We visit the directories of the robots txt, but we only get a login page on the path /harm/to/self. For the others we also only get a Forbidden. We visit the login page and see that it is a PHP page. Unfortunat
category: web
triggers: [robots writeups, xss, unknown, robots, writeups]
tools: [nmap, gobuster, ffuf, curl, python, file, cyberchef, docker]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-af8a6648af5f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Robots | Writeups

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-af8a6648af5f.json` (`TECH-8692923B3F6C9554`)
**Source validation:** `imported`

## When to use

- Robots | Writeups
- xss
- Unknown

## Steps

### 1. Recon

We start with an Nmap scan and find three open ports. On port 22 we have SSH and on port 80 and 9000 we have web servers. We get the robots.txt entries directly from the default script scan. We have some interesting directories from the robots.txt: We visit the index page of the site on port 80, but only get a Forbidden. On port 9000 we only have the Apache2 default page in front of us. We visit the directories of the robots txt, but we only get a login page on the path /harm/to/self. For the ot

**Expected:** reveals the PHP info page.

### 2. Reconstruct Credentials

Since we know how the initial passwords are composed [md5(username+ddmm)], we can write a script that generates all passwords for us and compares their hashes with the one found. This way we get to the original string and the hash of the original string which is the password. We execute our script, provide username and found hash, and we got a hit. We are able to log in via SSH as rigskard using the hash of the combined string. But we won't find the user.txt in the home directory of the user.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
