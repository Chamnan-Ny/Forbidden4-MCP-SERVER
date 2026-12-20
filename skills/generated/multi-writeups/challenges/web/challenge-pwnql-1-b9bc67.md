---
id: challenge-pwnql-1-b9bc67
name: PwnQL #1
description: Going to the website gives a login page. If you look at the source code then you will see this comment . Navigating to /login.php.bak downloads the file for us. login.php.bak Looking at the query we see that the password field is using the LIKE operator wich means we could use wildcards like '%' and '_'. Which means '%' can match the password exactly, thus the cred is admin:%
category: web
triggers: [pwnql 1, general, heroctf 2021, pwnql]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: blackviking27-ctfs-de6d91e2625c
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# PwnQL #1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `blackviking27-ctfs-de6d91e2625c.json` (`TECH-14CB13CFB9ECD6AB`)
**Source validation:** `imported`

## When to use

- PwnQL #1
- general
- HeroCTF 2021

## Steps

### 1. Solution

Going to the website gives a login page. If you look at the source code then you will see this comment . Navigating to /login.php.bak downloads the file for us. login.php.bak Looking at the query we see that the password field is using the LIKE operator wich means we could use wildcards like '%' and '_'. Which means '%' can match the password exactly, thus the cred is admin:% Documented artifact: prepare($sql, array(PDO::ATTR_CURSOR => PDO::CURSOR_FWDONLY)); $sth->execute(array(':username' => $username, ':password' => $password)); $users = $sth->fetchAll(); if (count($users) === 1) { $msg = 'Welcome back admin ! Here is your flag : ' . FLAG; } else { $msg = 'Wrong username or password.'; } }

**Expected:** we see that the password field is using the LIKE operator wich means we could use wildcards like '%' and '_'.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
