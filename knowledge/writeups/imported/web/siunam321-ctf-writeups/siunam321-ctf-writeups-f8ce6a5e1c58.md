# DC-9

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7EEBB27E12B024C`
> Repository: siunam321/CTF-Writeups
> Original path: Proving-Grounds-Play/DC-9/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Proving-Grounds-Play/DC-9/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

The war wages onward Author: Darren Released on: Jun 30, 2022 Difficulty: Intermediate Overall difficulty for me: Easy Initial foothold: Easy (If I didn't accidentally skiped one vulnerability, it'll be medium.) Privilege Escalation: Easy In this machine, I'm not using Offensive Security's Proving Grounds Play to interact with this machine, as I have some trouble the VPN. Hence, I downloaded the virtual machine image and imported to my VMWare Workstation.

## Concept

The war wages onward Author: Darren Released on: Jun 30, 2022 Difficulty: Intermediate Overall difficulty for me: Easy Initial foothold: Easy (If I didn't accidentally skiped one vulnerability, it'll be medium.) Privilege Escalation: Easy In this machine, I'm not using Offensive Security's Proving Grounds Play to interact with this machine, as I have some trouble the VPN. Hence, I downloaded the virtual machine image and imported to my VMWare Workstation.

## Objective

Reproduce the documented solution for DC-9 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HTTP on Port 80
- HTTP on Port 80 (command 2)
- HTTP on Port 80 (command 3)

## Tools

nmap, sqlmap, python, file, hydra

## Phases

### analysis: HTTP on Port 80

In the search.php, it's vulnerable to SQL Injection! Since I'm practicing OSCP Exam environment, I'll do this manually, as SQLMap is prohibited in OSCP Exam. First, let's test it suffers which type of SQL Injection, such as Union-based, Time-based, Error-based, etc. Full SQL Query: Looks like it suffers Union-based SQL Injection! Let's enumerate the entire DBMS(Database Management System) via SQL Injection! First, let's find out which DBMS is running on the target machine! We can confirm that th

Documented artifact:
' UNION ALL SELECT 1,2,3,4,5,6-- -

### analysis: HTTP on Port 80 (command 2)

In the search.php, it's vulnerable to SQL Injection! Since I'm practicing OSCP Exam environment, I'll do this manually, as SQLMap is prohibited in OSCP Exam. First, let's test it suffers which type of SQL Injection, such as Union-based, Time-based, Error-based, etc. Full SQL Query: Looks like it suffers Union-based SQL Injection! Let's enumerate the entire DBMS(Database Management System) via SQL Injection! First, let's find out which DBMS is running on the target machine! We can confirm that th

Documented artifact:
' UNION ALL SELECT NULL,NULL,NULL,NULL,NULL,@@version-- -

### analysis: HTTP on Port 80 (command 3)

In the search.php, it's vulnerable to SQL Injection! Since I'm practicing OSCP Exam environment, I'll do this manually, as SQLMap is prohibited in OSCP Exam. First, let's test it suffers which type of SQL Injection, such as Union-based, Time-based, Error-based, etc. Full SQL Query: Looks like it suffers Union-based SQL Injection! Let's enumerate the entire DBMS(Database Management System) via SQL Injection! First, let's find out which DBMS is running on the target machine! We can confirm that th

Documented artifact:
' UNION ALL SELECT NULL,NULL,NULL,NULL,NULL,database()-- -

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Proving-Grounds-Play/DC-9/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Proving-Grounds-Play/DC-9/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
