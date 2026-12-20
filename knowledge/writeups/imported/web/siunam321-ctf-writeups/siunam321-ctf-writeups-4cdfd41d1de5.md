# SQL injection UNION attack, retrieving multiple values in a single column

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7FAB8B33A19EAF8`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, retrieving multiple values in a single column! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection UNION attack, retrieving multiple values in a single column! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection UNION attack, retrieving multiple values in a single column and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter. And we found that this table has 2 columns. Now, to exploit this vulnerbility even further, we need find which column accept string data type via UNION clause: We can see that the first column doesn't accept string data type. How about the second column? It accept string data type! Then, we can enumerate this database much deeper! Let's find which DBMS(Database Management System) is using: DB

Documented artifact:
' UNION SELECT 'a',NULL-- -

### exploitation: Exploitation (command 2)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter. And we found that this table has 2 columns. Now, to exploit this vulnerbility even further, we need find which column accept string data type via UNION clause: We can see that the first column doesn't accept string data type. How about the second column? It accept string data type! Then, we can enumerate this database much deeper! Let's find which DBMS(Database Management System) is using: DB

Documented artifact:
' UNION SELECT NULL,'a'-- -

### exploitation: Exploitation (command 3)

Home page: In the previous labs, we found an SQL injection vulnerability in the product category filter. And we found that this table has 2 columns. Now, to exploit this vulnerbility even further, we need find which column accept string data type via UNION clause: We can see that the first column doesn't accept string data type. How about the second column? It accept string data type! Then, we can enumerate this database much deeper! Let's find which DBMS(Database Management System) is using: DB

Documented artifact:
' UNION SELECT NULL,version()-- -

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
