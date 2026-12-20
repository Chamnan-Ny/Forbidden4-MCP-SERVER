---
id: challenge-sql-injection-attack-listing-the-database-contents-on-oracle-4be34f
name: SQL injection attack, listing the database contents on Oracle
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, listing the database contents on Oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [sql injection attack listing the database contents on oracle, sql_injection, unknown, sql, injection, attack, listing, database, contents, oracle]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-9ac13450d02a
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection attack, listing the database contents on Oracle

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-9ac13450d02a.json` (`TECH-A9C0DD691ACD58FB`)
**Source validation:** `imported`

## When to use

- SQL injection attack, listing the database contents on Oracle
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we can confirm that this table has 2 columns. However, when we use the UNION clause, it outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement. To solve this error, we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter. Next, we need to find which column a Documented artifact: ' UNION SELECT NULL,NULL FROM dual-- -

**Expected:** outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement.

### 2. Exploitation (command 2)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we can confirm that this table has 2 columns. However, when we use the UNION clause, it outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement. To solve this error, we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter. Next, we need to find which column a Documented artifact: ' UNION SELECT 'string1','string2' FROM dual-- -

**Expected:** outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement.

### 3. Exploitation (command 3)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we can confirm that this table has 2 columns. However, when we use the UNION clause, it outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement. To solve this error, we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter. Next, we need to find which column a Documented artifact: ' UNION SELECT NULL,table_name FROM all_tables WHERE table_name LIKE '%user%'-- -

**Expected:** outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
