# SQL injection attack, listing the database contents on non-Oracle databases

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15EB723FC33A06B8`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-9/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-9/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, listing the database contents on non-Oracle databases! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, listing the database contents on non-Oracle databases! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection attack, listing the database contents on non-Oracle databases and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we found there are 2 columns in the current table, and both columns are accepting string data type. To extract the username and password of all users, I'll: Find out which DBMS(Database Management System) and it's version: DBMS information: PostgreSQL version 12.12 Then we can list all the table names. List all the table names: That's way too many tables. Let's exclude all the pg tables,

Documented artifact:
' UNION SELECT NULL,version()-- -

### exploitation: Exploitation (command 2)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we found there are 2 columns in the current table, and both columns are accepting string data type. To extract the username and password of all users, I'll: Find out which DBMS(Database Management System) and it's version: DBMS information: PostgreSQL version 12.12 Then we can list all the table names. List all the table names: That's way too many tables. Let's exclude all the pg tables,

Documented artifact:
' UNION SELECT NULL,table_name FROM information_schema.tables-- -

### exploitation: Exploitation (command 3)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter: And we found there are 2 columns in the current table, and both columns are accepting string data type. To extract the username and password of all users, I'll: Find out which DBMS(Database Management System) and it's version: DBMS information: PostgreSQL version 12.12 Then we can list all the table names. List all the table names: That's way too many tables. Let's exclude all the pg tables,

Documented artifact:
' UNION SELECT NULL,table_name FROM information_schema.tables WHERE table_name NOT LIKE '%pg%'-- -

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-9/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-9/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
