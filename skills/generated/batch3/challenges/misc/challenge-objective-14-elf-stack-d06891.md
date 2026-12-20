---
id: challenge-objective-14-elf-stack-d06891
name: OBJECTIVE 14 - Elf Stack
description: Difficulty: ❄️❄️❄️❄️❄️ Direct Link
category: misc
triggers: [objective 14 - elf stack, general, sans holiday hack challenge 2024, objective, elf, stack]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2024-5003f06c5a0e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 14 - Elf Stack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2024-5003f06c5a0e.json` (`TECH-E4097A51FDF7AE0C`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 14 - Elf Stack
- general
- SANS Holiday Hack Challenge 2024

## Steps

### 1. 🥇 GOLD MEDAL

Question 1: _What is the event.EventID number for Sysmon event logs relating to process creation?_ A quick Google Search tells us the answer is 1. Question 2: _How many unique values are there for the 'event_source' field in all of the logs?_ We already answered this in Q1 of Easy Mode, it’s 5. Question 3: _What is the event_source name that contains the email logs?_ We already answered this in Q6 of Easy Mode, it’s SnowGlowMailPxy. Question 4: _The North Pole network was compromised recently th Documented artifact: event_source : “SnowFlowMailPxy” and ((NOT event.ReceivedIP1 : 172.24.25.*) or (NOT event.ReceivedIP2 : 172.24.25.*))

### 2. 🥇 GOLD MEDAL (command 2)

Question 1: _What is the event.EventID number for Sysmon event logs relating to process creation?_ A quick Google Search tells us the answer is 1. Question 2: _How many unique values are there for the 'event_source' field in all of the logs?_ We already answered this in Q1 of Easy Mode, it’s 5. Question 3: _What is the event_source name that contains the email logs?_ We already answered this in Q6 of Easy Mode, it’s SnowGlowMailPxy. Question 4: _The North Pole network was compromised recently th Documented artifact: event_source : “WindowsEvent” and event.ProcessName : *howtosavexmas* and event.ProcessID : (NOT 4)

### 3. 🥇 GOLD MEDAL (command 3)

Question 1: _What is the event.EventID number for Sysmon event logs relating to process creation?_ A quick Google Search tells us the answer is 1. Question 2: _How many unique values are there for the 'event_source' field in all of the logs?_ We already answered this in Q1 of Easy Mode, it’s 5. Question 3: _What is the event_source name that contains the email logs?_ We already answered this in Q6 of Easy Mode, it’s SnowGlowMailPxy. Question 4: _The North Pole network was compromised recently th Documented artifact: event_source : “WindowsEvent” and event.ProcessID : 10014 and event.DestinationPort : * and event.DestinationIp : (NOT 172.24.25.*)

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
