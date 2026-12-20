# Web Gauntlet 3 picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD2DA38E9034BD86`
> Repository: url/picoctfsolutions-com-241da160a2
> Original path: https://picoctfsolutions.com/picoctf-2021-web-gauntlet-3
> Source: https://picoctfsolutions.com/picoctf-2021-web-gauntlet-3
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Final boss! Log in as admin using the SQLite-backed login form. More keywords are filtered this time, and the combined username + password input is capped at 25 characters. Visit /filter to see the full blocklist before attempting your bypass. Setup Open the challenge URL and check /filter to see blocked keywords. bash

## Concept

Final boss! Log in as admin using the SQLite-backed login form. More keywords are filtered this time, and the combined username + password input is capped at 25 characters. Visit /filter to see the full blocklist before attempting your bypass. Setup Open the challenge URL and check /filter to see blocked keywords. bash

## Objective

Reproduce the documented solution for Web Gauntlet 3 picoCTF 2021 Solution and recover the flag.

## Prerequisites

- SQL Injection Payload GeneratorGenerate SQL injection payloads for auth bypass, UNION extraction, blind SQLi, NoSQL operator injection, and sqlmap commands. Supports MySQL, PostgreSQL, SQLite, and MSSQL.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

sqlmap, curl, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The final gauntlet round blocks nearly all SQL keywords and restricts total input to 25 characters. The SQL Injection Payload Generator (Auth Bypass tab) shows the concat variant that keeps the payload under the character limit. For the broader filter bypass library, see the SQL Injection for CTF guide . 1. Step 1Enumerate the expanded blocklistObservationThe description names a /filter endpoint and a 25-char

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-241da160a2`
- Path: `https://picoctfsolutions.com/picoctf-2021-web-gauntlet-3`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-web-gauntlet-3

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
