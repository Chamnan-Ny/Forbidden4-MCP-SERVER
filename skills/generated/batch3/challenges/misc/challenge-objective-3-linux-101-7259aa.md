---
id: challenge-objective-3-linux-101-7259aa
name: OBJECTIVE 3 - Linux 101
description: _Completed by 44.45% of challenge participants_
category: misc
triggers: [objective 3 - linux 101, general, sans holiday hack challenge 2023, objective, linux]
tools: [curl, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2023-4a6d016da80e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 3 - Linux 101

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2023-4a6d016da80e.json` (`TECH-6CEE68663687AB30`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 3 - Linux 101
- general
- SANS Holiday Hack Challenge 2023

## Steps

### 1. PROCEDURE :

Type "yes" to begin: yes Perform a directory listing of your home directory to find a troll and retrieve a present! ~$ ls Now find the troll inside the troll. ~$ cat troll_19315479765589239 Great, now remove the troll in your home directory. ~$ rm troll_19315479765589239 Print the present working directory using a command. ~$ pwd Good job but it looks like another troll hid itself in your home directory. Find the hidden troll! ~$ ls -a Excellent, now find the troll in your command history. ~$ hi Documented artifact: 1 echo troll_9394554126440791 2 ls 3 cat troll_19315479765589239 4 rm troll_19315479765589239 5 pwd 6 ls -a 7 history

**Expected:** showcase/src/main/resources/tRoLl.

### 2. PROCEDURE : (command 2)

Type "yes" to begin: yes Perform a directory listing of your home directory to find a troll and retrieve a present! ~$ ls Now find the troll inside the troll. ~$ cat troll_19315479765589239 Great, now remove the troll in your home directory. ~$ rm troll_19315479765589239 Print the present working directory using a command. ~$ pwd Good job but it looks like another troll hid itself in your home directory. Find the hidden troll! ~$ ls -a Excellent, now find the troll in your command history. ~$ hi Documented artifact: >Trolls have blown the fuses in /home/elf/workshop/electrical. cd into electrical and rename blown_fuse0 to fuse0.

**Expected:** showcase/src/main/resources/tRoLl.

### 3. PROCEDURE : (command 3)

Type "yes" to begin: yes Perform a directory listing of your home directory to find a troll and retrieve a present! ~$ ls Now find the troll inside the troll. ~$ cat troll_19315479765589239 Great, now remove the troll in your home directory. ~$ rm troll_19315479765589239 Print the present working directory using a command. ~$ pwd Good job but it looks like another troll hid itself in your home directory. Find the hidden troll! ~$ ls -a Excellent, now find the troll in your command history. ~$ hi Documented artifact: >Now, make a symbolic link (symlink) named fuse1 that points to fuse0 `~/workshop/electrical$ ln -s fuse0 fuse1` >Make a copy of fuse1 named fuse2. `~/workshop/electrical$ cp fuse1 fuse2` >We need to make sure trolls don't come back. Add the characters "TROLL_REPELLENT" into the file fuse2. `~/workshop/electrical$ echo "TROLL_REPELLENT" >> fuse2` >Find the troll somewhere in /opt/troll_den.

**Expected:** showcase/src/main/resources/tRoLl.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
