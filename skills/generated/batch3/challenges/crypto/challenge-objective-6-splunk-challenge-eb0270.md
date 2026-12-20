---
id: challenge-objective-6-splunk-challenge-eb0270
name: Objective 6 – Splunk Challenge
description: Access the Splunk terminal in the Great Room. What is the name of the adversary group that Santa feared would attack KringleCon?
category: crypto
triggers: [objective 6 splunk challenge, general, sans holiday hack challenge 2020, objective, splunk, challenge]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2020-935572726159
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Objective 6 – Splunk Challenge

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2020-935572726159.json` (`TECH-85AE4AB9FDB1E704`)
**Source validation:** `imported`

## When to use

- Objective 6 – Splunk Challenge
- general
- SANS Holiday Hack Challenge 2020

## Steps

### 1. PROCEDURE:

This challenge was quite frustrating for me, as I had no idea of what Splunk is and no experience using it at all, and I couldn’t really understand why some of the filters I was using weren’t giving me any results at all. Nevertheless it was a massive learning experience and the sense of satisfaction having completed it successfully was immense 😄 Question 1 How many distinct MITRE ATT&CK techniques did Alice emulate? Ans: 26* Question 2 What are the names of the two indexes that contain the resu Documented artifact: ¦ tstats count where index=* by index

### 2. PROCEDURE: (command 2)

This challenge was quite frustrating for me, as I had no idea of what Splunk is and no experience using it at all, and I couldn’t really understand why some of the filters I was using weren’t giving me any results at all. Nevertheless it was a massive learning experience and the sense of satisfaction having completed it successfully was immense 😄 Question 1 How many distinct MITRE ATT&CK techniques did Alice emulate? Ans: 26* Question 2 What are the names of the two indexes that contain the resu Documented artifact: | tstats count where index=* by index | search index=T1059.003*

### 3. PROCEDURE: (command 3)

This challenge was quite frustrating for me, as I had no idea of what Splunk is and no experience using it at all, and I couldn’t really understand why some of the filters I was using weren’t giving me any results at all. Nevertheless it was a massive learning experience and the sense of satisfaction having completed it successfully was immense 😄 Question 1 How many distinct MITRE ATT&CK techniques did Alice emulate? Ans: 26* Question 2 What are the names of the two indexes that contain the resu Documented artifact: | index = attack | search OSTAP

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
