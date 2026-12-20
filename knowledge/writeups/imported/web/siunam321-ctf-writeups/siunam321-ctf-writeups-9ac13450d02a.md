# SQL injection attack, listing the database contents on Oracle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9C0DD691ACD58FB`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-10/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-10/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, listing the database contents on Oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, listing the database contents on Oracle! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection attack, listing the database contents on Oracle and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we can confirm that this table has 2 columns. However, when we use the UNION clause, it outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement. To solve this error, we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter. Next, we need to find which column a

Documented artifact:
' UNION SELECT NULL,NULL FROM dual-- -

**Expected:** outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement.

### exploitation: Exploitation (command 2)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we can confirm that this table has 2 columns. However, when we use the UNION clause, it outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement. To solve this error, we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter. Next, we need to find which column a

Documented artifact:
' UNION SELECT 'string1','string2' FROM dual-- -

**Expected:** outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement.

### exploitation: Exploitation (command 3)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we can confirm that this table has 2 columns. However, when we use the UNION clause, it outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement. To solve this error, we can use the dual in-memory table exploit the SQL injection vulnerbility in the product category filter. Next, we need to find which column a

Documented artifact:
' UNION SELECT NULL,table_name FROM all_tables WHERE table_name LIKE '%user%'-- -

**Expected:** outputs an 500 Internal Server Error HTTP status: In the 7th lab, we found that Oracle database must have FROM clause in SELECT statement.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-10/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-10/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
