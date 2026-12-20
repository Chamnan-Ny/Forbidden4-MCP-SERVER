---
id: challenge-sql-injection-union-attack-retrieving-multiple-values-in-a-single-column-658020
name: SQL injection UNION attack, retrieving multiple values in a single column
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, retrieving multiple values in a single column! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [sql injection union attack retrieving multiple values in a s, sql_injection, unknown, sql, injection, union, attack, retrieving, multiple, values]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-4cdfd41d1de5
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection UNION attack, retrieving multiple values in a single column

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-4cdfd41d1de5.json` (`TECH-E7FAB8B33A19EAF8`)
**Source validation:** `imported`

## When to use

- SQL injection UNION attack, retrieving multiple values in a single column
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter. And we found that this table has 2 columns. Now, to exploit this vulnerbility even further, we need find which column accept string data type via UNION clause: We can see that the first column doesn't accept string data type. How about the second column? It accept string data type! Then, we can enumerate this database much deeper! Let's find which DBMS(Database Management System) is using: DB Documented artifact: ' UNION SELECT 'a',NULL-- -

### 2. Exploitation (command 2)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter. And we found that this table has 2 columns. Now, to exploit this vulnerbility even further, we need find which column accept string data type via UNION clause: We can see that the first column doesn't accept string data type. How about the second column? It accept string data type! Then, we can enumerate this database much deeper! Let's find which DBMS(Database Management System) is using: DB Documented artifact: ' UNION SELECT NULL,'a'-- -

### 3. Exploitation (command 3)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter. And we found that this table has 2 columns. Now, to exploit this vulnerbility even further, we need find which column accept string data type via UNION clause: We can see that the first column doesn't accept string data type. How about the second column? It accept string data type! Then, we can enumerate this database much deeper! Let's find which DBMS(Database Management System) is using: DB Documented artifact: ' UNION SELECT NULL,version()-- -

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
