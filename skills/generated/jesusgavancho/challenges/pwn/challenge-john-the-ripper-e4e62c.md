---
id: challenge-john-the-ripper-e4e62c
name: john the ripper
description: To search the type of hash, we can add "--list=format" option.
category: pwn
triggers: [john the ripper, general, unknown, john, ripper]
tools: [john]
artifacts: [.conf, .txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-cc7f70e67e45
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# john the ripper

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-cc7f70e67e45.json` (`TECH-308FF7FA243CD372`)
**Source validation:** `imported`

## When to use

- john the ripper
- general
- Unknown

## Steps

### 1. Basics

To search the type of hash, we can add "--list=format" option.

```bash
john --format=raw-md5 --wordlist=wordlist.txt hash.txt
```

### 2. Basics (command 2)

To search the type of hash, we can add "--list=format" option.

```bash
john --list=formats
john --list=formats | grep -i sha
john --list=formats | grep -i md5
```

### 3. Custom Rules

Add custom rules to "/etc/john/john.conf" Generate

```bash
john --wordlist=./original-wordlist.txt --rules:Custom --stdout > new-wordlist.txt
```

**Expected:** [List.Rules:Custom] Az"[0-9][0-9][!?#$%&/()=]" "

### 4. Remove Cache (Crack Again)

If we can crack the hash that was cracked before, remove "john.pot" which stores cracked passwords.

```bash
rm ~/.john/john.pot
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
