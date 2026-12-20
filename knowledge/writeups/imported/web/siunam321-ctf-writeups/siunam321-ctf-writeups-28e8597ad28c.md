# SQL injection UNION attack, retrieving data from other tables

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FD502DDF77807AC`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, retrieving data from other tables! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, retrieving data from other tables! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection UNION attack, retrieving data from other tables and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found that the product category filter is vulnerable to SQL injection, and the query is being reflected to the application's response. Now, let's enumerate the number of columns in this table via UNION clause! When we try to select 3 columns, it returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns. How about 2 columns? No error this time! Next, we need to enumerate which column accepts string datatype: We can see th

Documented artifact:
' UNION SELECT NULL,NULL,NULL-- -

**Expected:** returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns.

### exploitation: Exploitation (command 2)

Home page: In the previous labs, we found that the product category filter is vulnerable to SQL injection, and the query is being reflected to the application's response. Now, let's enumerate the number of columns in this table via UNION clause! When we try to select 3 columns, it returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns. How about 2 columns? No error this time! Next, we need to enumerate which column accepts string datatype: We can see th

Documented artifact:
' UNION SELECT NULL,NULL-- -

**Expected:** returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns.

### exploitation: Exploitation (command 3)

Home page: In the previous labs, we found that the product category filter is vulnerable to SQL injection, and the query is being reflected to the application's response. Now, let's enumerate the number of columns in this table via UNION clause! When we try to select 3 columns, it returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns. How about 2 columns? No error this time! Next, we need to enumerate which column accepts string datatype: We can see th

Documented artifact:
' UNION SELECT 'SQL Injection 1','SQL Injection 2'-- -

**Expected:** returns a 500 Internal Server Error HTTP status, which means this database table has no 3 columns.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
