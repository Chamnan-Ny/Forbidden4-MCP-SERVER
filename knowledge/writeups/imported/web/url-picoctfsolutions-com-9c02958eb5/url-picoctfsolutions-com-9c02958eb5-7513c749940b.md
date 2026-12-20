# Web Gauntlet 2 picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-485FB069FD447106`
> Repository: url/picoctfsolutions-com-9c02958eb5
> Original path: https://picoctfsolutions.com/picoctf-2021-web-gauntlet-2
> Source: https://picoctfsolutions.com/picoctf-2021-web-gauntlet-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

This website looks familiar... Log in as admin, and use the filter to find the flag. Unlike Web Gauntlet 1, the filter here blocks keywords in a case-insensitive way, catching OR, or, Or, and oR alike. Visit the /filter endpoint to see what words and characters are blocked. Setup Open the challenge URL in your browser. Check /filter to see the current blocklist. bash

## Concept

This website looks familiar... Log in as admin, and use the filter to find the flag. Unlike Web Gauntlet 1, the filter here blocks keywords in a case-insensitive way, catching OR, or, Or, and oR alike. Visit the /filter endpoint to see what words and characters are blocked. Setup Open the challenge URL in your browser. Check /filter to see the current blocklist. bash

## Objective

Reproduce the documented solution for Web Gauntlet 2 picoCTF 2021 Solution and recover the flag.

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

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. When common keywords like OR are filtered, SQLite's concatenation operator is the standard bypass. The SQL Injection Payload Generator (Auth Bypass tab) includes the concat bypass variant. For the full bypass library, see the SQL Injection for CTF guide . 1. Step 1Inspect the filterObservationThe description mentions a dedicated /filter endpoint. Read the blocklist there before crafting anything, so you know

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-9c02958eb5`
- Path: `https://picoctfsolutions.com/picoctf-2021-web-gauntlet-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-web-gauntlet-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
