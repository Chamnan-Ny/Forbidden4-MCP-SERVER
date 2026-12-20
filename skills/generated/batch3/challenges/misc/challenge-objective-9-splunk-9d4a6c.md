---
id: challenge-objective-9-splunk-9d4a6c
name: OBJECTIVE 9 - Splunk!
description: Help Angel Candysalt solve the Splunk challenge in Santa's great hall. Fitzy Shortstack is in Santa's lobby, and he knows a few things about Splunk. What does Santa call you when when you complete the analysis?
category: misc
triggers: [objective 9 - splunk, general, sans holiday hack challenge 2021, objective, splunk]
tools: [netcat, git, docker]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2021-d33b5a8a00eb
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 9 - Splunk!

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2021-d33b5a8a00eb.json` (`TECH-E659A6B7AD4687E9`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 9 - Splunk!
- general
- SANS Holiday Hack Challenge 2021

## Steps

### 1. Task 1:

Answer: git status Documented artifact: index=main sourcetype=journald source=Journald:Microsoft-Windows-Sysmon/Operational EventCode=1| top limit=50 CommandLine

### 2. Task 2:

Answer: git@github.com:elfnp3/partnerapi.git Documented artifact: index=main sourcetype=journald source=Journald:Microsoft-Windows-Sysmon/Operational EventCode=1 user=eddie CommandLine=git*origin*

### 3. Task 3:

Answer: docker compose up Documented artifact: index=main sourcetype=journald source=Journald:Microsoft-Windows-Sysmon/Operational CommandLine=docker*

### 4. Task 4:

Answer: https://github.com/snoopysecurity/dvws-node Documented artifact: index=main sourcetype=github_json "alert.html_url"=*

### 5. Task 5:

Answer: holiday-utils-js Documented artifact: index=main *javascript*

### 6. Task 7:

Answer: 6 Documented artifact: index=main EventDescription="Process creation" ParentProcessId=6788

### 7. Task 8:

Answer: preinstall.sh Documented artifact: index=main EventDescription="Process creation" ProcessId=6788

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
