---
id: challenge-undiscovered-c1a8e0
name: Undiscovered
description: Write-up for Tryhackme room Undiscovered. Difficulty Level - Medium Start with nmap scan as usual. after that i tried directory brute-force with gobuster but no luck, since we add the domain name to our "/etc/hosts" maybe its something to do with sub-domains. using "wfuzz" we can brute-force subdomain now we need to add those sub domain to "/etc/hosts" to access. when we go to manager.undiscovered.thm we can see CMS type and version, with those details we can search for exploit available in Exploit Database i found these 2 vulnerable exploits. 1. RiteCMS 2.2.1 - Remote Code Execution (Authenti
category: crypto
triggers: [undiscovered, general, unknown]
tools: [nmap, gobuster, curl, file, hydra]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: munazzir-tryhackme-writeup-aba8f67810f0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Undiscovered

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `munazzir-tryhackme-writeup-aba8f67810f0.json` (`TECH-9CB70BC8E1B7DD23`)
**Source validation:** `imported`

## When to use

- Undiscovered
- general
- Unknown

## Steps

### 1. Privilege Escalation

again run the linpeas get more details as user leonard "vim.basic" look suspicious so i went to checked the GTFOBINS, with suggested method we can escalate. Finally Root!! Hack the planet, spread the knowledge!!

```bash
/usr/bin/vim.basic -c ':py3 import os; os.setuid(0); os.execl("/bin/sh", "sh", "-c", "reset; exec sh")'
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
