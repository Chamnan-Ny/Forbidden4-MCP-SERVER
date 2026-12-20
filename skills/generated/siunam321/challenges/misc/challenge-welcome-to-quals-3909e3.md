---
id: challenge-welcome-to-quals-3909e3
name: Welcome to Quals
description: 517 solves / 10 points Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: misc
triggers: [welcome to quals, encoding, def con ctf qualifier 2023, welcome, quals]
tools: [netcat, cyberchef]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f587932b1325
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Welcome to Quals

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f587932b1325.json` (`TECH-665247E27ECF0FFC`)
**Source validation:** `imported`

## When to use

- Welcome to Quals
- encoding
- DEF CON CTF Qualifier 2023

## Steps

### 1. Find the flag

In this challenge, we can nc into the challenge: In here, we can enter a payload... Ah... What payload?? Oh! Looks like it's using sh to execute our input. However, our input is rotated?? Let's rotate it back in CyberChef: Yep! ROT13. So, in order to execute arbitrary shell commands, we can rotate our payload first: Nice! Let's find the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:21:37(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:23(HKT)] └> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001 Ticket please: <REDACTED_FLAG> Hello challenger, enter your payload below: jubnzv;vq user uid=1000(user) gid=1000(user) groups=1000(user) ... ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:41(HKT)] └> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001 Ticket please: <REDACTED_FLAG> Hello challenger, enter your payload 

### 2. Find the flag (command 2)

In this challenge, we can nc into the challenge: In here, we can enter a payload... Ah... What payload?? Oh! Looks like it's using sh to execute our input. However, our input is rotated?? Let's rotate it back in CyberChef: Yep! ROT13. So, in order to execute arbitrary shell commands, we can rotate our payload first: Nice! Let's find the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:23:08(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
flagplzzzzz
sh: 1: syntcymmmmm: not found
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:23(HKT)] └> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001 Ticket please: <REDACTED_FLAG> Hello challenger, enter your payload below: jubnzv;vq user uid=1000(user) gid=1000(user) groups=1000(user) ... ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:41(HKT)] └> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001 Ticket please: <REDACTED_FLAG> Hello challenger, enter your payload 

### 3. Find the flag (command 3)

In this challenge, we can nc into the challenge: In here, we can enter a payload... Ah... What payload?? Oh! Looks like it's using sh to execute our input. However, our input is rotated?? Let's rotate it back in CyberChef: Yep! ROT13. So, in order to execute arbitrary shell commands, we can rotate our payload first: Nice! Let's find the flag! Flag: <REDACTED_FLAG>

```bash
┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:33:36(HKT)]
└> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Hello challenger, enter your payload below:
png /jrypbzr_synt.gkg
<REDACTED_FLAG>
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:23(HKT)] └> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001 Ticket please: <REDACTED_FLAG> Hello challenger, enter your payload below: jubnzv;vq user uid=1000(user) gid=1000(user) groups=1000(user) ... ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/Intro)-[2023.05.27|09:32:41(HKT)] └> nc welcome-to-quals-vfnva65rlchqk.shellweplayaga.me 10001 Ticket please: <REDACTED_FLAG> Hello challenger, enter your payload 

## Placeholders to review

`DEF`, `CON`, `HKT`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
