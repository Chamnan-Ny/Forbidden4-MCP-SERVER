---
id: challenge-dotnetnuke-dnn-e6c88e
name: DotNetNuke (DNN)
description: If you enter as administrator in DNN it's easy to obtain RCE.
category: misc
triggers: [dotnetnuke dnn, general, unknown, dotnetnuke, dnn]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-f6bbbb9d67d2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DotNetNuke (DNN)

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-f6bbbb9d67d2.json` (`TECH-01B5BC745E572A70`)
**Source validation:** `imported`

## When to use

- DotNetNuke (DNN)
- general
- Unknown

## Steps

### 1. Via SQL

A SQL console is accessible under the Settings page where you can enable xp_cmdshell and run operating system commands. Use these lines to enable xp_cmdshell: And press "Run Script" to run that sQL sentences. Then, use something like the following to run OS commands: Documented artifact: EXEC sp_configure 'show advanced options', '1' RECONFIGURE EXEC sp_configure 'xp_cmdshell', '1' RECONFIGURE

### 2. Via SQL (command 2)

A SQL console is accessible under the Settings page where you can enable xp_cmdshell and run operating system commands. Use these lines to enable xp_cmdshell: And press "Run Script" to run that sQL sentences. Then, use something like the following to run OS commands: Documented artifact: xp_cmdshell 'whoami'

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
