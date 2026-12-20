---
id: challenge-bumblebee-c188c0
name: Bumblebee
description: To do the initial analysis the file was opened in . We first looked for areas within the database where useful information can be contained and found and To get the schema we ran the following command: This identified the useful fields To identify the users within the system we searched through table using the following search: This search revealed two users that could be contractors and , where only has actively been logged in and his IP address was , we now use this to correlate logs across the database and . We now search through the table and find a single post by the IP address and the us
category: forensics
triggers: [bumblebee, general, ctf 11]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-05e4f9f92e9e
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Bumblebee

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-05e4f9f92e9e.json` (`TECH-AA99E91AA9589FDA`)
**Source validation:** `imported`

## When to use

- Bumblebee
- general
- CTF 11

## Steps

### 1. Initial Analysis

To do the initial analysis the file was opened in . We first looked for areas within the database where useful information can be contained and found and To get the schema we ran the following command: This identified the useful fields To identify the users within the system we searched through table using the following search: This search revealed two users that could be contractors and , where only has actively been logged in and his IP address was , we now use this to correlate logs across th Documented artifact: http://{target_ip}/update.php

**Expected:** phpbb.sqlite3 DB Browser for SQLite ... phpbb_users phpbb_log ... user_id,username,user_email,user_lastvisit,user_ip ... phpbb_users ... apoole apoole1 apoole1 ... {target_ip} ... access.log ... phpbb_posts {target_ip} ... 52 ... post_text ... Greetings everyone, ... I am just a visiting IT Contractor, it's a fantastic company y'all have here. I hope to work with you all again soon. ... Regards, Alex Poole ... phpbb_token ... hidden zbzbz1234 ... sethidden() ... hidden true ... sethidden() POST 

### 2. 3. What is the

of the malicious post that the contractor made?

**Expected:** post_id 9

### 3. 5. When did the contractor log into the forum as the administrator?

Format YYYY-MM-DD HH:MM:SS UTC

**Expected:** 2023-04-26 10:53:12

### 4. 8. What time did the contractor add themselves to the Administrator group?

Format YYYY-MM-DD HH:MM:SS UTC

**Expected:** 2023-04-26 10:53:51

### 5. 10. What was the size in bytes of the database backup as stated by

?

**Expected:** access.log 34707

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
