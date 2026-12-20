---
id: challenge-dc-9-5c02da
name: DC-9
description: The war wages onward Author: Darren Released on: Jun 30, 2022 Difficulty: Intermediate Overall difficulty for me: Easy Initial foothold: Easy (If I didn't accidentally skiped one vulnerability, it'll be medium.) Privilege Escalation: Easy In this machine, I'm not using Offensive Security's Proving Grounds Play to interact with this machine, as I have some trouble the VPN. Hence, I downloaded the virtual machine image and imported to my VMWare Workstation.
category: web
triggers: [dc-9, sql_injection, unknown]
tools: [nmap, sqlmap, python, file, hydra]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-f8ce6a5e1c58
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# DC-9

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-f8ce6a5e1c58.json` (`TECH-D7EEBB27E12B024C`)
**Source validation:** `imported`

## When to use

- DC-9
- sql_injection
- Unknown

## Steps

### 1. HTTP on Port 80

In the search.php, it's vulnerable to SQL Injection! Since I'm practicing OSCP Exam environment, I'll do this manually, as SQLMap is prohibited in OSCP Exam. First, let's test it suffers which type of SQL Injection, such as Union-based, Time-based, Error-based, etc. Full SQL Query: Looks like it suffers Union-based SQL Injection! Let's enumerate the entire DBMS(Database Management System) via SQL Injection! First, let's find out which DBMS is running on the target machine! We can confirm that th Documented artifact: ' UNION ALL SELECT 1,2,3,4,5,6-- -

### 2. HTTP on Port 80 (command 2)

In the search.php, it's vulnerable to SQL Injection! Since I'm practicing OSCP Exam environment, I'll do this manually, as SQLMap is prohibited in OSCP Exam. First, let's test it suffers which type of SQL Injection, such as Union-based, Time-based, Error-based, etc. Full SQL Query: Looks like it suffers Union-based SQL Injection! Let's enumerate the entire DBMS(Database Management System) via SQL Injection! First, let's find out which DBMS is running on the target machine! We can confirm that th Documented artifact: ' UNION ALL SELECT NULL,NULL,NULL,NULL,NULL,@@version-- -

### 3. HTTP on Port 80 (command 3)

In the search.php, it's vulnerable to SQL Injection! Since I'm practicing OSCP Exam environment, I'll do this manually, as SQLMap is prohibited in OSCP Exam. First, let's test it suffers which type of SQL Injection, such as Union-based, Time-based, Error-based, etc. Full SQL Query: Looks like it suffers Union-based SQL Injection! Let's enumerate the entire DBMS(Database Management System) via SQL Injection! First, let's find out which DBMS is running on the target machine! We can confirm that th Documented artifact: ' UNION ALL SELECT NULL,NULL,NULL,NULL,NULL,database()-- -

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
