# Irish-Name-Repo 3 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8E3446032A649D81`
> Repository: url/picoctfsolutions-com-f7f8cc43ba
> Original path: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-3
> Source: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-3
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Even more SQL injection. A plain authentication-bypass payload returns a blank page instead of logging you in. The twist is hidden in the page source: a debug parameter that, when enabled, shows the server is transforming your input before it reaches the query.

## Concept

Even more SQL injection. A plain authentication-bypass payload returns a blank page instead of logging you in. The twist is hidden in the page source: a debug parameter that, when enabled, shows the server is transforming your input before it reaches the query.

## Objective

Reproduce the documented solution for Irish-Name-Repo 3 picoCTF 2019 Solution and recover the flag.

## Prerequisites

- SQL Injection Payload GeneratorGenerate SQL injection payloads for auth bypass, UNION extraction, blind SQLi, NoSQL operator injection, and sqlmap commands. Supports MySQL, PostgreSQL, SQLite, and MSSQL.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

sqlmap, curl, python

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. This is the third and hardest challenge in the Irish-Name-Repo series. Work through Irish-Name-Repo 1 and Irish-Name-Repo 2 first. The SQL Injection for CTF guide covers authentication bypass, including challenges where the input is encoded before injection. The SQL Injection Payload Generator can generate the pre-ROT13 payloads - encode the output before submitting. 1. Step 1Find the hidden debug parameter i

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-f7f8cc43ba`
- Path: `https://picoctfsolutions.com/picoctf-2019-irish-name-repo-3`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-3

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
