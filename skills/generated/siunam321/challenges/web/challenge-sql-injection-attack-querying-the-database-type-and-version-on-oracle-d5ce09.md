---
id: challenge-sql-injection-attack-querying-the-database-type-and-version-on-oracle-d5ce09
name: SQL injection attack, querying the database type and version on Oracle
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, querying the database type and version on Oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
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
source_playbook: siunam321-ctf-writeups-111e014ef1bf
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection attack, querying the database type and version on Oracle

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-111e014ef1bf.json` (`TECH-2F1A57BF7636AC40`)
**Source validation:** `imported`

## When to use

- SQL injection attack, querying the database type and version on Oracle
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, there is an SQL injection vulnerability in the product category filter: We found that the number of columns is 2. Then, we need to find which column accepts string data type: Wait, Internal Server Error?? After googling a little bit, there is a StackOverflow post talking about this: Oracle database must have FROM clause in SELECT statement: And we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter! Payload: Now, Documented artifact: ' UNION ALL SELECT NULL,NULL-- -

### 2. Exploitation (command 2)

Home page: In the previous labs, there is an SQL injection vulnerability in the product category filter: We found that the number of columns is 2. Then, we need to find which column accepts string data type: Wait, Internal Server Error?? After googling a little bit, there is a StackOverflow post talking about this: Oracle database must have FROM clause in SELECT statement: And we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter! Payload: Now, Documented artifact: ' UNION ALL SELECT 'a','a' FROM dual-- -

### 3. Exploitation (command 3)

Home page: In the previous labs, there is an SQL injection vulnerability in the product category filter: We found that the number of columns is 2. Then, we need to find which column accepts string data type: Wait, Internal Server Error?? After googling a little bit, there is a StackOverflow post talking about this: Oracle database must have FROM clause in SELECT statement: And we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter! Payload: Now, Documented artifact: ' UNION ALL SELECT NULL,banner FROM v$version-- -

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
