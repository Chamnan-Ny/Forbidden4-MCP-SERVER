# Irish-Name-Repo 2 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6993DE043A8772B0`
> Repository: url/picoctfsolutions-com-2b775d79ac
> Original path: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-2
> Source: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

There is a new Irish-Name-Repo website. Can you log in as admin?

## Concept

There is a new Irish-Name-Repo website. Can you log in as admin?

## Objective

Reproduce the documented solution for Irish-Name-Repo 2 picoCTF 2019 Solution and recover the flag.

## Prerequisites

- SQL Injection Payload GeneratorGenerate SQL injection payloads for auth bypass, UNION extraction, blind SQLi, NoSQL operator injection, and sqlmap commands. Supports MySQL, PostgreSQL, SQLite, and MSSQL.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

sqlmap

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. This is the second challenge in the Irish-Name-Repo series - start with Irish-Name-Repo 1 if you haven't already. Unlike IR-1, this level adds a server-side SQLi filter that blocks the obvious OR 1=1 payloads, and it has a hidden debug=1 form field that echoes the built query so you can see what to bypass. The SQL Injection for CTF guide covers comment-based bypasses and other authentication-bypass techniques

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-2b775d79ac`
- Path: `https://picoctfsolutions.com/picoctf-2019-irish-name-repo-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
