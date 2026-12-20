---
id: challenge-blind-os-command-injection-with-output-redirection-e37453
name: Blind OS command injection with output redirection
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Blind OS command injection with output redirection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [blind os command injection with output redirection, command_injection, unknown, blind, command, injection, output, redirection]
tools: [file]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1f3be6829c24
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Blind OS command injection with output redirection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1f3be6829c24.json` (`TECH-7314094116CAB8F9`)
**Source validation:** `imported`

## When to use

- Blind OS command injection with output redirection
- command_injection
- Unknown

## Steps

### 1. Exploitation

Home page: Feedback page: In the previous lab, we found that the email parameter is vulnerable to blind OS command injection: Payload: Now, instead of triggering a time delay, we can also redirect the command's output to a file, and stored it to where we can access. Typically you'll stored the output to a static file, like images. In the home page, we can see there are some product images: Let's find where they are: As you can see, they are at /image. To redirect command's output to a file, we c

```bash
|| ping -c 10 127.0.0.1%0a
```

**Expected:** output to a file, and stored it to where we can access.

### 2. Exploitation (command 2)

Home page: Feedback page: In the previous lab, we found that the email parameter is vulnerable to blind OS command injection: Payload: Now, instead of triggering a time delay, we can also redirect the command's output to a file, and stored it to where we can access. Typically you'll stored the output to a static file, like images. In the home page, we can see there are some product images: Let's find where they are: As you can see, they are at /image. To redirect command's output to a file, we c

```bash
|| whoami > /var/www/images/whoami.txt%0a
```

**Expected:** output to a file, and stored it to where we can access.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
