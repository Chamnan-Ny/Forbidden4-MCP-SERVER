---
id: challenge-sql-injection-attack-listing-the-database-contents-on-non-oracle-databases-e95947
name: SQL injection attack, listing the database contents on non-Oracle databases
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, listing the database contents on non-Oracle databases! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [sql injection attack listing the database contents on non-or, sql_injection, unknown, sql, injection, attack, listing, database, contents, non-oracle]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-1d2aba934f4b
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection attack, listing the database contents on non-Oracle databases

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-1d2aba934f4b.json` (`TECH-15EB723FC33A06B8`)
**Source validation:** `imported`

## When to use

- SQL injection attack, listing the database contents on non-Oracle databases
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we found there are 2 columns in the current table, and both columns are accepting string data type. To extract the username and password of all users, I'll: Find out which DBMS(Database Management System) and it's version: DBMS information: PostgreSQL version 12.12 Then we can list all the table names. List all the table names: That's way too many tables. Let's exclude all the pg tables, Documented artifact: ' UNION SELECT NULL,version()-- -

### 2. Exploitation (command 2)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we found there are 2 columns in the current table, and both columns are accepting string data type. To extract the username and password of all users, I'll: Find out which DBMS(Database Management System) and it's version: DBMS information: PostgreSQL version 12.12 Then we can list all the table names. List all the table names: That's way too many tables. Let's exclude all the pg tables, Documented artifact: ' UNION SELECT NULL,table_name FROM information_schema.tables-- -

### 3. Exploitation (command 3)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we found there are 2 columns in the current table, and both columns are accepting string data type. To extract the username and password of all users, I'll: Find out which DBMS(Database Management System) and it's version: DBMS information: PostgreSQL version 12.12 Then we can list all the table names. List all the table names: That's way too many tables. Let's exclude all the pg tables, Documented artifact: ' UNION SELECT NULL,table_name FROM information_schema.tables WHERE table_name NOT LIKE '%pg%'-- -

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
