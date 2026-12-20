# Visible error-based SQL injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-939218D4A1F9B7BF`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-13/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-13/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Visible error-based SQL injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Visible error-based SQL injection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★★☆☆☆☆☆

## Objective

Reproduce the documented solution for Visible error-based SQL injection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: When we go to /, it sets a new cookie called TrackingId: Now, since tracking ID is very likely to be parsed to a SQL query, we can try to do SQL injection. To do so, I'll first try to output an error via an invalid SQL syntax query: When we modify that, it outputs a very verbose error: Misconfiguration of the database sometimes results in verbose error messages. These can provide information that may be useful to an attacker, like the above error: This shows the full query that the ap

Documented artifact:
wInK1AsJQtbzlaFg'

**Expected:** ERROR: invalid input syntax for type integer: "Example data"

### exploitation: Exploitation (command 2)

Home page: When we go to /, it sets a new cookie called TrackingId: Now, since tracking ID is very likely to be parsed to a SQL query, we can try to do SQL injection. To do so, I'll first try to output an error via an invalid SQL syntax query: When we modify that, it outputs a very verbose error: Misconfiguration of the database sometimes results in verbose error messages. These can provide information that may be useful to an attacker, like the above error: This shows the full query that the ap

Documented artifact:
SELECT * FROM tracking WHERE id = 'wInK1AsJQtbzlaFg''

**Expected:** ERROR: invalid input syntax for type integer: "Example data"

### exploitation: Exploitation (command 3)

Home page: When we go to /, it sets a new cookie called TrackingId: Now, since tracking ID is very likely to be parsed to a SQL query, we can try to do SQL injection. To do so, I'll first try to output an error via an invalid SQL syntax query: When we modify that, it outputs a very verbose error: Misconfiguration of the database sometimes results in verbose error messages. These can provide information that may be useful to an attacker, like the above error: This shows the full query that the ap

Documented artifact:
wInK1AsJQtbzlaFg' OR 1=1-- -

**Expected:** ERROR: invalid input syntax for type integer: "Example data"

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-13/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-13/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
