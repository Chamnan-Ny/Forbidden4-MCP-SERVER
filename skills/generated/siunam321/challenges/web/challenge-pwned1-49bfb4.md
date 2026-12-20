---
id: challenge-pwned1-49bfb4
name: Pwned1
description: Welcome to my another writeup! In this Offensive Security's Proving Grounds Play Pwned1 machine, there are tons of stuff that's worth learning! Without further ado, let's dive in.
category: web
triggers: [pwned1, general, unknown]
tools: [gobuster, wget, file, docker]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-5abcf10c413f
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Pwned1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-5abcf10c413f.json` (`TECH-07F7B9AD0498B7A7`)
**Source validation:** `imported`

## When to use

- Pwned1
- general
- Unknown

## Steps

### 1. ariana to selena

There are 3 users in this machine. sudo -l: ariana can run sudo /home/messenger.sh as user selena. messenger.sh: sudo -u selena /home/messenger.sh Since the messenger.sh Bash script accepts anything that we typed, we can abuse the msg varible. We can type bash -i to get a shell that's belong to user selena. But what if we type bash -i? It'll become: Which can be abused for escalate our privilege to selena!

```bash
# Read our input and store it as msg varible
read -p "Enter message for $name :" msg

# Errors will be redirected to /dev/null.
$msg 2> /dev/null
```

### 2. ariana to selena (command 2)

There are 3 users in this machine. sudo -l: ariana can run sudo /home/messenger.sh as user selena. messenger.sh: sudo -u selena /home/messenger.sh Since the messenger.sh Bash script accepts anything that we typed, we can abuse the msg varible. We can type bash -i to get a shell that's belong to user selena. But what if we type bash -i? It'll become: Which can be abused for escalate our privilege to selena!

```bash
bash -i 2> /dev/null
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
