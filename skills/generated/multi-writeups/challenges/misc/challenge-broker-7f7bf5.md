---
id: challenge-broker-7f7bf5
name: Broker
description: Write-up for Tryhackme room Broker. Difficulty Level - Medium As we can see website is running on port 8161, when we can browse to port we can see service called "ActiveMQ" which look little old. as you can see there is admin login link try to login with standerd credential one these cred will work,after login first thought to check the exploit database. looks like its vulnerable for Directory Traversal, we could upload webshell to "/fileserver" you can download webshell here tennc, or if you using kali as your OS we already have webshell in your PC just use this command to locate. I will be u
category: misc
triggers: [broker, general, unknown]
tools: [nmap, curl, netcat, python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: munazzir-tryhackme-writeup-a81b1ee3d7d8
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Broker

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `munazzir-tryhackme-writeup-a81b1ee3d7d8.json` (`TECH-F772ED838300D32F`)
**Source validation:** `imported`

## When to use

- Broker
- general
- Unknown

## Steps

### 1. Privilege Escalation

lets see which command user can perform with sudo permission type "sudo -l" we can execute subscribe.py in /opt directory which we have write permission also that mean all need to add small code or completely replace it and we will get root shell from it. add above code and save the file and execute with "sudo". we finally root. Happy Hacking!!!

**Expected:** import os os.system("bash")

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
