# Irish-Name-Repo 1 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F96C679881DD5263`
> Repository: url/picoctfsolutions-com-e1c335b3c9
> Original path: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-1
> Source: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

There is a website with a login page. Can you log in? The application is vulnerable to SQL injection. Setup Web Open the challenge login page in your browser.

## Concept

There is a website with a login page. Can you log in? The application is vulnerable to SQL injection. Setup Web Open the challenge login page in your browser.

## Objective

Reproduce the documented solution for Irish-Name-Repo 1 picoCTF 2019 Solution and recover the flag.

## Prerequisites

- SQL Injection Payload GeneratorGenerate SQL injection payloads for auth bypass, UNION extraction, blind SQLi, NoSQL operator injection, and sqlmap commands. Supports MySQL, PostgreSQL, SQLite, and MSSQL.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

sqlmap, python, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. New to SQL injection? SQL Injection for CTF covers authentication bypass, UNION extraction, blind SQLi, and sqlmap. Use the SQL Injection Payload Generator to generate and copy bypass payloads directly. Once you solve this, try the harder variants: Irish-Name-Repo 2 (encoded input) and Irish-Name-Repo 3 (admin-only bypass). 1. Step 1Inject SQL into the username fieldObservationThe description says outright th

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-e1c335b3c9`
- Path: `https://picoctfsolutions.com/picoctf-2019-irish-name-repo-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-irish-name-repo-1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
