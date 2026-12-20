---
id: challenge-objective-2-recover-the-tolkien-ring-426cfa
name: OBJECTIVE 2 - Recover the Tolkien Ring (1cf858)
description: Investigate the Windows event log mystery in the terminal or offline. Get hints for this challenge by typing hint in the upper panel of the Windows Event Logs terminal.
category: misc
triggers: [objective 2 - recover the tolkien ring, scripting, sans holiday hack challenge 2022, objective, recover, tolkien, ring]
tools: [file]
artifacts: [.log]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2022-e05e57fb8296
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 2 - Recover the Tolkien Ring

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2022-e05e57fb8296.json` (`TECH-8C5216C470F5B01F`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 2 - Recover the Tolkien Ring
- scripting
- SANS Holiday Hack Challenge 2022

## Steps

### 1. PROCEDURE :

The terminal provides us with a Windows Powershell log export as a text file called powershell.evtx.log Q1: What month/day/year did the attack take place? For example, 09/05/2021 A1: First things first – let’s extract a list of dates found in the log file. We can use grep with a regex expression for this: Q2: An attacker got a secret from a file. What was the original file’s name? A2: By searching for log entries that happened on the 12/24/2022 and that contained the Add-Content powershell strin

```bash
cat powershell.evtx.log | grep -o -E “[0-9]{1,2}/[0-9]{1,2}/[0-9]{4}” | uniq | sort
```

### 2. PROCEDURE : (command 2)

The terminal provides us with a Windows Powershell log export as a text file called powershell.evtx.log Q1: What month/day/year did the attack take place? For example, 09/05/2021 A1: First things first – let’s extract a list of dates found in the log file. We can use grep with a regex expression for this: Q2: An attacker got a secret from a file. What was the original file’s name? A2: By searching for log entries that happened on the 12/24/2022 and that contained the Add-Content powershell strin

```bash
cat powershell.evtx.log | grep 12/24/2022 -B 4 | grep Add-Content
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
