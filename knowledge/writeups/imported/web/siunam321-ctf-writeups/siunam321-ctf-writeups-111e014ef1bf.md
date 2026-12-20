# SQL injection attack, querying the database type and version on Oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F1A57BF7636AC40`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-7/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-7/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, querying the database type and version on Oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, querying the database type and version on Oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection attack, querying the database type and version on Oracle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In the previous labs, there is an SQL injection vulnerability in the product category filter: We found that the number of columns is 2. Then, we need to find which column accepts string data type: Wait, Internal Server Error?? After googling a little bit, there is a StackOverflow post talking about this: Oracle database must have FROM clause in SELECT statement: And we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter! Payload: Now,

Documented artifact:
' UNION ALL SELECT NULL,NULL-- -

### exploitation: Exploitation (command 2)

Home page: In the previous labs, there is an SQL injection vulnerability in the product category filter: We found that the number of columns is 2. Then, we need to find which column accepts string data type: Wait, Internal Server Error?? After googling a little bit, there is a StackOverflow post talking about this: Oracle database must have FROM clause in SELECT statement: And we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter! Payload: Now,

Documented artifact:
' UNION ALL SELECT 'a','a' FROM dual-- -

### exploitation: Exploitation (command 3)

Home page: In the previous labs, there is an SQL injection vulnerability in the product category filter: We found that the number of columns is 2. Then, we need to find which column accepts string data type: Wait, Internal Server Error?? After googling a little bit, there is a StackOverflow post talking about this: Oracle database must have FROM clause in SELECT statement: And we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter! Payload: Now,

Documented artifact:
' UNION ALL SELECT NULL,banner FROM v$version-- -

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-7/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-7/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
