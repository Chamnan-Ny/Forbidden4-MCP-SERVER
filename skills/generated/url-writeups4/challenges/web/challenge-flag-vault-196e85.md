---
id: challenge-flag-vault-196e85
name: Flag Vault
description: > Source: https://www.ztz0.com/writeups/2025/tryhackme-hackfinity-battle/pwn/flag-vault [Binary Exploitation](/writeups/2025/tryhackme-hackfinity-battle/pwn) # Flag Vault PointsN/A SolvesN/A > No description. * * * The challenge is a simple buffer overflow challenge. void login(){ char password[100] = ""; char username[100] = ""; printf("Username: "); gets(username); // If I disable the password, nobody will get in. //printf("Password: "); //gets(password); if(!strcmp(username, "bytereaper") && !strcmp(password, "5up3rP4zz123Byte")){ print_flag(); } else{ printf("Wrong password! No flag for yo
category: web
triggers: [flag vault, web, flag, vault]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups4-2026-12-03-cd411bb0cc9f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Flag Vault

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups4-2026-12-03-cd411bb0cc9f.json` (`TECH-5CDE77397FD86BE3`)
**Source validation:** `imported`

## When to use

- Flag Vault
- web

## Steps

### 1. Reproduce the writeup

> Source: https://www.ztz0.com/writeups/2025/tryhackme-hackfinity-battle/pwn/flag-vault [Binary Exploitation](/writeups/2025/tryhackme-hackfinity-battle/pwn) # Flag Vault PointsN/A SolvesN/A > No description. * * * The challenge is a simple buffer overflow challenge. void login(){ char password[100] = ""; char username[100] = ""; printf("Username: "); gets(username); // If I disable the password, nobody will get in. //printf("Password: "); //gets(password); if(!strcmp(username, "bytereaper") && !strcmp(password, "5up3rP4zz123Byte")){ print_flag(); } else{ printf("Wrong password! No flag for you.

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
