# No Sql Injection picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84E2495D0B977BF5`
> Repository: url/picoctfsolutions-com-5c24386582
> Original path: https://picoctfsolutions.com/picoctf-2024-no-sql-injection
> Source: https://picoctfsolutions.com/picoctf-2024-no-sql-injection
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you try to get access to this website to get the flag? You can download the source here. The website is running here. Can you log in? Setup Web proxy Download the challenge source to study app/utils/seed.ts and app/utils/database.ts. Open the target site (linked in the challenge) and monitor the /api/login request in DevTools Network tab.

## Concept

Can you try to get access to this website to get the flag? You can download the source here. The website is running here. Can you log in? Setup Web proxy Download the challenge source to study app/utils/seed.ts and app/utils/database.ts. Open the target site (linked in the challenge) and monitor the /api/login request in DevTools Network tab.

## Objective

Reproduce the documented solution for No Sql Injection picoCTF 2024 Solution and recover the flag.

## Prerequisites

- SQL Injection Payload GeneratorGenerate SQL injection payloads for auth bypass, UNION extraction, blind SQLi, NoSQL operator injection, and sqlmap commands. Supports MySQL, PostgreSQL, SQLite, and MSSQL.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite, sqlmap, curl, strings, cyberchef

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The SQL Injection for CTF guide covers NoSQL operator injection (used here) alongside classic SQL injection techniques. The SQL Injection Payload Generator (NoSQL Injection tab) generates the $ne operator payload and curl command used in this challenge. The Burp Suite for picoCTF guide covers the Repeater workflow for testing operator payloads against the login endpoint without retyping the JSON body every ti

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-5c24386582`
- Path: `https://picoctfsolutions.com/picoctf-2024-no-sql-injection`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-no-sql-injection

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
