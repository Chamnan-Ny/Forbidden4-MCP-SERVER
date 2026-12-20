---
id: challenge-visible-error-based-sql-injection-93d111
name: Visible error-based SQL injection
description: Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Visible error-based SQL injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆
category: web
triggers: [visible error-based sql injection, sql_injection, unknown, visible, error-based, sql, injection]
tools: []
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-2f9613805a8c
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Visible error-based SQL injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-2f9613805a8c.json` (`TECH-939218D4A1F9B7BF`)
**Source validation:** `imported`

## When to use

- Visible error-based SQL injection
- sql_injection
- Unknown

## Steps

### 1. Exploitation

Home page: When we go to /, it sets a new cookie called TrackingId: Now, since tracking ID is very likely to be parsed to a SQL query, we can try to do SQL injection. To do so, I'll first try to output an error via an invalid SQL syntax query: When we modify that, it outputs a very verbose error: Misconfiguration of the database sometimes results in verbose error messages. These can provide information that may be useful to an attacker, like the above error: This shows the full query that the ap Documented artifact: wInK1AsJQtbzlaFg'

**Expected:** ERROR: invalid input syntax for type integer: "Example data"

### 2. Exploitation (command 2)

Home page: When we go to /, it sets a new cookie called TrackingId: Now, since tracking ID is very likely to be parsed to a SQL query, we can try to do SQL injection. To do so, I'll first try to output an error via an invalid SQL syntax query: When we modify that, it outputs a very verbose error: Misconfiguration of the database sometimes results in verbose error messages. These can provide information that may be useful to an attacker, like the above error: This shows the full query that the ap Documented artifact: SELECT * FROM tracking WHERE id = 'wInK1AsJQtbzlaFg''

**Expected:** ERROR: invalid input syntax for type integer: "Example data"

### 3. Exploitation (command 3)

Home page: When we go to /, it sets a new cookie called TrackingId: Now, since tracking ID is very likely to be parsed to a SQL query, we can try to do SQL injection. To do so, I'll first try to output an error via an invalid SQL syntax query: When we modify that, it outputs a very verbose error: Misconfiguration of the database sometimes results in verbose error messages. These can provide information that may be useful to an attacker, like the above error: This shows the full query that the ap Documented artifact: wInK1AsJQtbzlaFg' OR 1=1-- -

**Expected:** ERROR: invalid input syntax for type integer: "Example data"

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
