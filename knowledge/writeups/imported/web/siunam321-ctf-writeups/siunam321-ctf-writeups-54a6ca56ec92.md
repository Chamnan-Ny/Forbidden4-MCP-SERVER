# SQL injection attack, querying the database type and version on MySQL and Microsoft

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82075B12D83DED37`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-8/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-8/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, querying the database type and version on MySQL and Microsoft! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection attack, querying the database type and version on MySQL and Microsoft! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection attack, querying the database type and version on MySQL and Microsoft and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found that there is an SQL injection vulnerability in the product category filter: And we found that there are 2 columns in this table. To find the database version, we need to: Find out which column accepts string data type: Both are accepting string data type. List the DBMS(Database Management System) version via version():

Documented artifact:
' UNION SELECT 'string1','string2'-- -

### exploitation: Exploitation (command 2)

Home page: In the previous labs, we found that there is an SQL injection vulnerability in the product category filter: And we found that there are 2 columns in this table. To find the database version, we need to: Find out which column accepts string data type: Both are accepting string data type. List the DBMS(Database Management System) version via version():

Documented artifact:
' UNION SELECT NULL,version()-- -

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-8/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-8/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
