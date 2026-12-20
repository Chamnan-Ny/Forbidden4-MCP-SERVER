---
id: challenge-sql-injection-attack-querying-the-database-type-and-version-on-mysql-and-microsoft-9d1161
name: SQL injection attack, querying the database type and version on MySQL and Microsoft
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, querying the database type and version on MySQL and Microsoft! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [sql injection attack querying the database type and version , sql_injection, unknown, sql, injection, attack, querying, database, type, version]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-54a6ca56ec92
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection attack, querying the database type and version on MySQL and Microsoft

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-54a6ca56ec92.json` (`TECH-82075B12D83DED37`)
**Source validation:** `imported`

## When to use

- SQL injection attack, querying the database type and version on MySQL and Microsoft
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found that there is an SQL injection vulnerability in the product category filter: And we found that there are 2 columns in this table. To find the database version, we need to: Find out which column accepts string data type: Both are accepting string data type. List the DBMS(Database Management System) version via version(): Documented artifact: ' UNION SELECT 'string1','string2'-- -

### 2. Exploitation (command 2)

Home page: In the previous labs, we found that there is an SQL injection vulnerability in the product category filter: And we found that there are 2 columns in this table. To find the database version, we need to: Find out which column accepts string data type: Both are accepting string data type. List the DBMS(Database Management System) version via version(): Documented artifact: ' UNION SELECT NULL,version()-- -

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
