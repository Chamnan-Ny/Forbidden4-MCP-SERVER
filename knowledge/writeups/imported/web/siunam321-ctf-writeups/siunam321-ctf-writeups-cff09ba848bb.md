# SQL injection UNION attack, finding a column containing text

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93763CC1C895152D`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, finding a column containing text! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, finding a column containing text! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection UNION attack, finding a column containing text and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

strings

## Phases

### exploitation: Exploitation

Home page: Objective: Retrieve the string F46d4g from the database. In the previous lab, we found a SQL injection vulnerability in the filter page: And we found the number of columns is 3 via this payload: ' ORDER BY 3-- -. Now, we need to output the string F46d4g. To do so, I'll find which column is accepting string datatype: If the datatype doesn't allow strings, it returns a 500 Internal Server Error HTTP status. If the datatype accept strings: It has no error! After finding the correct colum

Documented artifact:
' UNION SELECT NULL,NULL,'a'-- -

**Expected:** output the string F46d4g.

### exploitation: Exploitation (command 2)

Home page: Objective: Retrieve the string F46d4g from the database. In the previous lab, we found a SQL injection vulnerability in the filter page: And we found the number of columns is 3 via this payload: ' ORDER BY 3-- -. Now, we need to output the string F46d4g. To do so, I'll find which column is accepting string datatype: If the datatype doesn't allow strings, it returns a 500 Internal Server Error HTTP status. If the datatype accept strings: It has no error! After finding the correct colum

Documented artifact:
' UNION SELECT NULL,'SQL Injection',NULL-- -

**Expected:** output the string F46d4g.

### exploitation: Exploitation (command 3)

Home page: Objective: Retrieve the string F46d4g from the database. In the previous lab, we found a SQL injection vulnerability in the filter page: And we found the number of columns is 3 via this payload: ' ORDER BY 3-- -. Now, we need to output the string F46d4g. To do so, I'll find which column is accepting string datatype: If the datatype doesn't allow strings, it returns a 500 Internal Server Error HTTP status. If the datatype accept strings: It has no error! After finding the correct colum

Documented artifact:
' UNION SELECT NULL,'F46d4g',NULL-- -

**Expected:** output the string F46d4g.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
