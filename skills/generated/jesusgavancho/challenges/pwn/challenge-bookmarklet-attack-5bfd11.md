---
id: challenge-bookmarklet-attack-5bfd11
name: bookmarklet attack
description: Attackers induce victims to add their malicious link into the bookmark menu as below. In addition, if the current website does not set HttpOnly flag on the Set-Cookie response header, attackers can get the victim's cookie and send it to the malicious website as below.
category: pwn
triggers: [bookmarklet attack, general, unknown, bookmarklet, attack]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-81219fdc7df3
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# bookmarklet attack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-81219fdc7df3.json` (`TECH-136C550A8E473048`)
**Source validation:** `imported`

## When to use

- bookmarklet attack
- general
- Unknown

## Steps

### 1. Malicious Links

Attackers induce victims to add their malicious link into the bookmark menu as below. In addition, if the current website does not set HttpOnly flag on the Set-Cookie response header, attackers can get the victim's cookie and send it to the malicious website as below. Documented artifact: Drag and drop the following link into the bookmark menu to access easily! Example.com

### 2. Malicious Links (command 2)

Attackers induce victims to add their malicious link into the bookmark menu as below. In addition, if the current website does not set HttpOnly flag on the Set-Cookie response header, attackers can get the victim's cookie and send it to the malicious website as below. Documented artifact: Drag and drop me the following link into the bookmark menu to access easily! Example.com

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
