---
id: challenge-pwnkit-0a1208
name: Pwnkit
description: In other words, it affects virtually every mainstream Linux system on the planet. This room will provide an overview of the vulnerability, as well as recommendations to patch affected systems. A vulnerable machine has also been attached to allow you to try the vulnerability for yourself! Without further ado, let's begin.*
category: misc
triggers: [pwnkit, general, unknown]
tools: [file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-14d579360e63
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Pwnkit

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-14d579360e63.json` (`TECH-E3FB8E0AD3B1176A`)
**Source validation:** `imported`

## When to use

- Pwnkit
- general
- Unknown

## Steps

### 1. What is Polkit?

lkit can be used to determine whether you have the requisite permissions. It is integrated with systemd and is much more configurable than the traditional sudo system. Indeed, it is sometimes referred to as the "sudo of systemd", providing a granular system with which to assign permissions to users. When interacting with polkit we can use the pkexec utility — it is this program that contains the Pwnkit vulnerability. As an example of using the utility, attempting to run the useradd command throu

**Expected:** pkexec useradd test1234

### 2. ssh

==tryhackme:TryHackMe123!== ==<REDACTED_FLAG>==

```bash
gcc cve-2021-4034-poc.c -o exploit
```

### 3. ssh (command 2)

==tryhackme:TryHackMe123!== ==<REDACTED_FLAG>==

```bash
./exploit
```

### 4. ssh (command 3)

==tryhackme:TryHackMe123!== ==<REDACTED_FLAG>==

```bash
cd /root/flag.txt
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
