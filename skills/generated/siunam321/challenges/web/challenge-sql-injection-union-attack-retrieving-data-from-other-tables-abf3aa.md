---
id: challenge-sql-injection-union-attack-retrieving-data-from-other-tables-abf3aa
name: SQL injection UNION attack, retrieving data from other tables
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, retrieving data from other tables! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [sql injection union attack retrieving data from other tables, sql_injection, unknown, sql, injection, union, attack, retrieving, data, other]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-28e8597ad28c
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection UNION attack, retrieving data from other tables

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-28e8597ad28c.json` (`TECH-6FD502DDF77807AC`)
**Source validation:** `imported`

## When to use

- SQL injection UNION attack, retrieving data from other tables
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found that the product category filter is vulnerable to SQL injection, and the query is being reflected to the application's response. Now, let's enumerate the number of columns in this table via UNION clause! When we try to select 3 columns, it returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns. How about 2 columns? No error this time! Next, we need to enumerate which column accepts string datatype: We can see th Documented artifact: ' UNION SELECT NULL,NULL,NULL-- -

**Expected:** returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns.

### 2. Exploitation (command 2)

Home page: In the previous labs, we found that the product category filter is vulnerable to SQL injection, and the query is being reflected to the application's response. Now, let's enumerate the number of columns in this table via UNION clause! When we try to select 3 columns, it returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns. How about 2 columns? No error this time! Next, we need to enumerate which column accepts string datatype: We can see th Documented artifact: ' UNION SELECT NULL,NULL-- -

**Expected:** returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns.

### 3. Exploitation (command 3)

Home page: In the previous labs, we found that the product category filter is vulnerable to SQL injection, and the query is being reflected to the application's response. Now, let's enumerate the number of columns in this table via UNION clause! When we try to select 3 columns, it returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns. How about 2 columns? No error this time! Next, we need to enumerate which column accepts string datatype: We can see th Documented artifact: ' UNION SELECT 'SQL Injection 1','SQL Injection 2'-- -

**Expected:** returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
