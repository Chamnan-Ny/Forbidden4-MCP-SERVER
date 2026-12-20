---
id: challenge-buffer-overflow-privilege-escalation-3c5f52
name: buffer overflow privilege escalation
description: There are various PoC online. https://github.com/lockedbyte/CVE-Exploits/tree/master/CVE-2021-3156. https://github.com/blasty/CVE-2021-3156
category: pwn
triggers: [buffer overflow privilege escalation, buffer_overflow, unknown, buffer, overflow, privilege, escalation]
tools: [wget, python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5c999498d188
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# buffer overflow privilege escalation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5c999498d188.json` (`TECH-867FC5BC70B45C7F`)
**Source validation:** `imported`

## When to use

- buffer overflow privilege escalation
- buffer_overflow
- Unknown

## Steps

### 1. 1. Check Enabling the Pwfeedback in /etc/sudoers

If so, when running sudo command and inputting password, asterisk will be displayed. You can make it the buffer overflow.

```bash
cat /etc/sudoers

# -------------------------------------------

...
Defaults pwfeadback
...
```

### 2. 5. Execute the Payload in Remote Machine

After that, you'll get a root shell.

```bash
chmod 700 ./exploit
./exploit
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
