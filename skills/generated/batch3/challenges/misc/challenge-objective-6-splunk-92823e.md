---
id: challenge-objective-6-splunk-92823e
name: Objective 6 - Splunk
description: 1. What is the short host name of Professor Banas’ computer? Just read through the chat with #ELFU SOC: ANS: sweetums
category: misc
triggers: [objective 6 - splunk, encoding, sans holiday hack challenge 2019, objective, splunk]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2019-58f1f2a3269b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Objective 6 - Splunk

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2019-58f1f2a3269b.json` (`TECH-2331512A17791961`)
**Source validation:** `imported`

## When to use

- Objective 6 - Splunk
- encoding
- SANS Holiday Hack Challenge 2019

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: index=main sourcetype=stoq | table _time results{}.workers.smtp.to results{}.workers.smtp.from results{}.workers.smtp.subject results{}.workers.smtp.body | sort - _time "Holiday Cheer Assignment Submission"

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: index=main sourcetype=stoq | table _time results{}.workers.smtp.to results{}.workers.smtp.from results{}.workers.smtp.subject results{}.workers.smtp.body | sort - _time "Holiday Cheer Assignment Submission" password

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: index=main sourcetype=stoq "results{}.workers.smtp.from"="bradly buttercups " | eval results = spath(_raw, "results{}") | mvexpand results | eval path=spath(results, "archivers.filedir.path"), filename=spath(results, "payload_meta.extra_data.filename"), fullpath=path."/".filename | search fullpath!="" | table filename,fullpath

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
