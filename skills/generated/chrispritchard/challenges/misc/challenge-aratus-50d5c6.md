---
id: challenge-aratus-50d5c6
name: Aratus
description: Public tryhackme write-up for Aratus.
category: misc
triggers: [aratus, general, tryhackme]
tools: [curl, file, tcpdump, hashcat, john]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: chrispritchard-ctf-writeups-69d8b614cc0d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Aratus

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-69d8b614cc0d.json` (`TECH-56B95304B61E07E7`)
**Source validation:** `imported`

## When to use

- Aratus
- general
- TryHackMe

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
# file: [redacted]
# owner: automation
# group: automation
user::rw-
user:theodore:rw-
group::rw-
mask::rw-
other::r--
```

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: - name: [redacted] copy: src: "/bin/sh" dest: "/tmp/sh" owner: root group: root mode: 04777 notify: [redacted] when: [redacted] | bool

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
