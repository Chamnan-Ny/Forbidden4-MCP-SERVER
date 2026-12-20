---
id: challenge-machine-devvortex-8f1a1d
name: Machine: Devvortex
description: User Flag: ✓ System Flag: ✓ About Devvortex is an easy-difficulty Linux machine that features a Joomla CMS that is vulnerable to information disclosure. Accessing the service&#039;s configuration file reveals plaintext credentials that lead to Administrative access to the Joomla instance. With administrative access, the Joomla template is modified to include malicious PHP code and gain a shell. After gaining a shell and enumerating the database contents, hashed credentials are obtained, which are cracked and lead to SSH access to the machine. Post-exploitation enumeration reveals that the user
category: misc
triggers: [machine devvortex, encoding, ctf 11, machine, devvortex]
tools: [nmap, gobuster, ffuf, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-bcf458b217ee
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Machine: Devvortex

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-bcf458b217ee.json` (`TECH-C14AC5800C2207F7`)
**Source validation:** `imported`

## When to use

- Machine: Devvortex
- encoding
- CTF 11

## Steps

### 1. Exploitation

User Flag: ✓ System Flag: ✓ About Devvortex is an easy-difficulty Linux machine that features a Joomla CMS that is vulnerable to information disclosure. Accessing the service&#039;s configuration file reveals plaintext credentials that lead to Administrative access to the Joomla instance. With administrative access, the Joomla template is modified to include malicious PHP code and gain a shell. After gaining a shell and enumerating the database contents, hashed credentials are obtained, which ar Documented artifact: { "data": [ { "id": 3173, "title": "Task 1", "description": "How many open TCP ports are listening on Devvortex?", "hint": "Start enumerating the host with `nmap`.", "type": { "id": 0, "text": "task" }, "task_type": { "id": 0, "text": "text" }, "prerequisite_id": null, "completed": false, "masked_flag": "number, such as 3, 17, or 4567", "options": [] }, { "id": 3174, "title": "Task 2", "description": "What subdomain is configured on the target's web server?", "hint": "When 

**Expected:** reveals plaintext credentials that lead to Administrative access to the Joomla instance.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
