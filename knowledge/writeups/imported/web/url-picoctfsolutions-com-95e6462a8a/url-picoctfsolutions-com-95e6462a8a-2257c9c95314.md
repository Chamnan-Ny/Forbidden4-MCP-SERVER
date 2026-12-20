# Web Gauntlet picoCTF 2020 Mini-Competition Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A73D458592BE017`
> Repository: url/picoctfsolutions-com-95e6462a8a
> Original path: https://picoctfsolutions.com/picoctf-2020-mini-competition-web-gauntlet
> Source: https://picoctfsolutions.com/picoctf-2020-mini-competition-web-gauntlet
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you beat the filters? Log in as admin across 5 progressive rounds, each adding more filtered SQL keywords. Check /filter.php to see what is being filtered in each round. The flag is in a comment in that page after completing all rounds. Setup Remote Navigate to the Web Gauntlet challenge URL and open the login page. Open the /filter.php page on the same host to see exactly which keywords are blocked in the current round. Always check the raw HTTP response to see what query was executed. If your cookie keeps getting reset, use a private browser window.

## Concept

Can you beat the filters? Log in as admin across 5 progressive rounds, each adding more filtered SQL keywords. Check /filter.php to see what is being filtered in each round. The flag is in a comment in that page after completing all rounds. Setup Remote Navigate to the Web Gauntlet challenge URL and open the login page. Open the /filter.php page on the same host to see exactly which keywords are blocked in the current round. Always check the raw HTTP response to see what query was executed. If your cookie keeps getting reset, use a private browser window.

## Objective

Reproduce the documented solution for Web Gauntlet picoCTF 2020 Mini-Competition Solution and recover the flag.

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

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Five rounds of escalating SQL keyword filters. Use the SQL Injection Payload Generator to generate and copy auth bypass payloads. The SQL Injection for CTF guide covers the operator bypass used in later rounds when OR is blocked. 1. Step 1Round 1 - filter: orObservationfilter.php shows only the keyword 'or' is blocked. A SQL comment (--) can truncate the query after the username and skip the password check, w

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-95e6462a8a`
- Path: `https://picoctfsolutions.com/picoctf-2020-mini-competition-web-gauntlet`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2020-mini-competition-web-gauntlet

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
