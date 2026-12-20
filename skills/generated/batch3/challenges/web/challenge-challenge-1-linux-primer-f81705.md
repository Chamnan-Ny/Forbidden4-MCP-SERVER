---
id: challenge-challenge-1-linux-primer-f81705
name: CHALLENGE 1 - Linux Primer
description: 1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the workshop. 9. A munchkin is hiding in one of the workshop toolboxes. Use "grep" while ignoring case 
category: web
triggers: [challenge 1 - linux primer, command_injection, sans holiday hack challenge 2020, challenge, linux, primer]
tools: [curl, python, strings, file, cyberchef]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2020-251d16278b29
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# CHALLENGE 1 - Linux Primer

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2020-251d16278b29.json` (`TECH-FCA851E5BF1F7AE2`)
**Source validation:** `imported`

## When to use

- CHALLENGE 1 - Linux Primer
- command_injection
- SANS Holiday Hack Challenge 2020

## Steps

### 1. PROCEDURE :

1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the

```bash
ls
```

**Expected:** $ pwd ... $ history ... $ env ... $ ln -s fuse0 fuse1 ... $ ps –e ... $ netstat –napt ... $ kill 28786 ... $ exit

### 2. PROCEDURE : (command 2)

1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the

```bash
cat munchkin_19315479765589239
```

**Expected:** $ pwd ... $ history ... $ env ... $ ln -s fuse0 fuse1 ... $ ps –e ... $ netstat –napt ... $ kill 28786 ... $ exit

### 3. PROCEDURE : (command 3)

1. Perform a directory listing of your home directory to find a munchkin and retrieve a lollipop! 2. Now find the munchkin inside the munchkin. 3. Great, now remove the munchkin in your home directory. 4. Print the present working directory using a command. 5. Good job but it looks like another munchkin hid itself in you home directory. Find the hidden munchkin! 6. Excellent, now find the munchkin in your command history. 7. Find the munchkin in your environment variables. 8. Next, head into the

```bash
rm munchkin_19315479765589239
```

**Expected:** $ pwd ... $ history ... $ env ... $ ln -s fuse0 fuse1 ... $ ps –e ... $ netstat –napt ... $ kill 28786 ... $ exit

### 4. Level 7:

Yeah.,..this is about as far as my coding skills can get me :/ Documented artifact: for (x = 1; x < 9; x += 4) { elf.moveDown(x) lever(x - 1) elf.moveLeft(x + 1) lever(x) elf.moveUp(x + 2) lever(x + 1) elf.moveRight(x + 3) lever(x + 2) } elf.moveUp(2) elf.moveLeft(4) elf.tell_munch(cleansum) function lever(num) { elf.pull_lever(num) } function cleansum(arg) { var filtered = arg.filter(Number) for (var i = 0; i < filtered.length; i++) { total += filtered[i] } return total }

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
