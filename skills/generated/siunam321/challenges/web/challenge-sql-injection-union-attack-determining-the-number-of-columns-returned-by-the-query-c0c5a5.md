---
id: challenge-sql-injection-union-attack-determining-the-number-of-columns-returned-by-the-query-c0c5a5
name: SQL injection UNION attack, determining the number of columns returned by the query
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, determining the number of columns returned by the query! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [sql injection union attack determining the number of columns, sql_injection, unknown, sql, injection, union, attack, determining, number, columns]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-857aea7420f4
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# SQL injection UNION attack, determining the number of columns returned by the query

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-857aea7420f4.json` (`TECH-4F70D7EDCE5DF004`)
**Source validation:** `imported`

## When to use

- SQL injection UNION attack, determining the number of columns returned by the query
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: As you can see, there are 2 pages in here: filter and product. In the lab background, it said: an SQL injection vulnerability in the product category filter. Let's click one of those filters! We can see that there is a GET parameter called category. Let's try to enumerate the column numbers via ORDER BY clause! When we ORDER BY 4 indexes, it returns a 500 Internal Server Error HTTP status. However, when we ORDER BY 3 indexes: It has no error! Which means we found the number of columns Documented artifact: /filter?category=' ORDER BY 4-- -

**Expected:** [...] Refine your search: All Clothing, shoes and accessories Corporate gifts Food & Drink Lifestyle Toys & Games Dancing In The Dark $99.37 View details

### 2. Exploitation (command 2)

Home page: As you can see, there are 2 pages in here: filter and product. In the lab background, it said: an SQL injection vulnerability in the product category filter. Let's click one of those filters! We can see that there is a GET parameter called category. Let's try to enumerate the column numbers via ORDER BY clause! When we ORDER BY 4 indexes, it returns a 500 Internal Server Error HTTP status. However, when we ORDER BY 3 indexes: It has no error! Which means we found the number of columns Documented artifact: /filter?category=' ORDER BY 3-- -

**Expected:** [...] Refine your search: All Clothing, shoes and accessories Corporate gifts Food & Drink Lifestyle Toys & Games Dancing In The Dark $99.37 View details

### 3. Exploitation (command 3)

Home page: As you can see, there are 2 pages in here: filter and product. In the lab background, it said: an SQL injection vulnerability in the product category filter. Let's click one of those filters! We can see that there is a GET parameter called category. Let's try to enumerate the column numbers via ORDER BY clause! When we ORDER BY 4 indexes, it returns a 500 Internal Server Error HTTP status. However, when we ORDER BY 3 indexes: It has no error! Which means we found the number of columns Documented artifact: /filter?category=' UNION SELECT NULL,NULL,NULL,NULL-- -

**Expected:** [...] Refine your search: All Clothing, shoes and accessories Corporate gifts Food & Drink Lifestyle Toys & Games Dancing In The Dark $99.37 View details

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
