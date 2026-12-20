---
id: challenge-sql-injection-union-attack-finding-a-column-containing-text-11b4c2
name: SQL injection UNION attack, finding a column containing text
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, finding a column containing text! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [sql injection union attack finding a column containing text, sql_injection, unknown, sql, injection, union, attack, finding, column, containing]
tools: [strings]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-cff09ba848bb
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection UNION attack, finding a column containing text

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-cff09ba848bb.json` (`TECH-93763CC1C895152D`)
**Source validation:** `imported`

## When to use

- SQL injection UNION attack, finding a column containing text
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: Objective: Retrieve the string F46d4g from the database. In the previous lab, we found a SQL injection vulnerability in the filter page: And we found the number of columns is 3 via this payload: ' ORDER BY 3-- -. Now, we need to output the string F46d4g. To do so, I'll find which column is accepting string datatype: If the datatype doesn't allow strings, it returns a 500 Internal Server Error HTTP status. If the datatype accept strings: It has no error! After finding the correct colum Documented artifact: ' UNION SELECT NULL,NULL,'a'-- -

**Expected:** output the string F46d4g.

### 2. Exploitation (command 2)

Home page: Objective: Retrieve the string F46d4g from the database. In the previous lab, we found a SQL injection vulnerability in the filter page: And we found the number of columns is 3 via this payload: ' ORDER BY 3-- -. Now, we need to output the string F46d4g. To do so, I'll find which column is accepting string datatype: If the datatype doesn't allow strings, it returns a 500 Internal Server Error HTTP status. If the datatype accept strings: It has no error! After finding the correct colum Documented artifact: ' UNION SELECT NULL,'SQL Injection',NULL-- -

**Expected:** output the string F46d4g.

### 3. Exploitation (command 3)

Home page: Objective: Retrieve the string F46d4g from the database. In the previous lab, we found a SQL injection vulnerability in the filter page: And we found the number of columns is 3 via this payload: ' ORDER BY 3-- -. Now, we need to output the string F46d4g. To do so, I'll find which column is accepting string datatype: If the datatype doesn't allow strings, it returns a 500 Internal Server Error HTTP status. If the datatype accept strings: It has no error! After finding the correct colum Documented artifact: ' UNION SELECT NULL,'F46d4g',NULL-- -

**Expected:** output the string F46d4g.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
