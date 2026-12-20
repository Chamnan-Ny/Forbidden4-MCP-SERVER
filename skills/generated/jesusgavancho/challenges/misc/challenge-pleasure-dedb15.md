---
id: challenge-pleasure-dedb15
name: Pleasure
description: Public ctf 11 write-up for Pleasure.
category: misc
triggers: [pleasure, general, ctf 11]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-3076756b22eb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Pleasure

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-3076756b22eb.json` (`TECH-11664B82675ED40A`)
**Source validation:** `imported`

## When to use

- Pleasure
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Detected ss and lsof, executing related commands... Port: 33060, PID: 783 —> Command: /usr/sbin/mysqld Port: 3306, PID: 783 —> Command: /usr/sbin/mysqld Port: 8080, PID: 731 —> Command: nginx: master process /usr/sbin/nginx -g daemon on; master_process on; Port: 80, PID: 731 —> Command: nginx: master process /usr/sbin/nginx -g daemon on; master_process on; Port: 53, PID: 527 —> Command: /lib/systemd/systemd-resolved Port: 22, PID: 768 —> Command: sshd: /usr/sbin/sshd -D [listener] 0 of 10-100 st

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** [+] URL: http://valentine.htb/ [{target_ip}] [+] Started: Sun Apr 13 21:30:11 2025 Interesting Finding(s): [+] Headers | Interesting Entry: Server: nginx/1.18.0 (Ubuntu) | Found By: Headers (Passive Detection) | Confidence: 100% [+] XML-RPC seems to be enabled: http://valentine.htb/xmlrpc.php | Found By: Link Tag (Passive Detection) | Confidence: 100% | Confirmed By: Direct Access (Aggressive Detection), 100% confidence | References: | - http://codex.wordpress.org/XML-RPC_Pingback_API | - https:

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
