---
id: challenge-watch-tower-cc57db
name: Watch Tower
description: Public ctf 11 write-up for Watch Tower.
category: misc
triggers: [watch tower, general, ctf 11, watch, tower]
tools: [tshark]
artifacts: [.pcapng]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-ca9bbeeabb10
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Watch Tower

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-ca9bbeeabb10.json` (`TECH-C5C65C82C9DC0A81`)
**Source validation:** `imported`

## When to use

- Watch Tower
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
┌──(randark㉿kali)-[~/tmp]
└─$ tshark -r tower_logs.pcapng -T fields -Y "(ip.src == {target_ip}) && (modbus.func_code == 16)" -e modbus.reference_num | awk '{for(i=1;i<=NF;i++) printf("%c", $i); print ""}' | tr -d "\n"
4LR0P3Un8F-<REDACTED_FLAG>-r6ZJa0
```

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: <REDACTED_FLAG>

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
