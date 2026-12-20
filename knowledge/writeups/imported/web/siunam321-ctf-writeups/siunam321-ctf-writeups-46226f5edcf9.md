# SQL injection vulnerability allowing login bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3F50539DF9669FC7`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/SQL-Injection/SQLi-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection vulnerability allowing login bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: SQL injection vulnerability allowing login bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for SQL injection vulnerability allowing login bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Explotation
- Explotation (command 2)
- Explotation (command 3)

## Phases

### analysis: Explotation

Home page: We can see that there is a My account link, let's enumerate that page! It's a login form! We can try to guess the administrator user's password! Like administrator:password Nope. It didn't work. Now, let's try to do a SQL injection to bypass the authentication! Imagine this is the login SQL statement: Since there is no protection against SQL injection, we can injection some malicious payloads in the username field! To login as administrator without the password, we can: Payload: New S

Documented artifact:
SELECT * FROM users WHERE username = '' AND password = ''

### analysis: Explotation (command 2)

Home page: We can see that there is a My account link, let's enumerate that page! It's a login form! We can try to guess the administrator user's password! Like administrator:password Nope. It didn't work. Now, let's try to do a SQL injection to bypass the authentication! Imagine this is the login SQL statement: Since there is no protection against SQL injection, we can injection some malicious payloads in the username field! To login as administrator without the password, we can: Payload: New S

Documented artifact:
administrator'-- -

### analysis: Explotation (command 3)

Home page: We can see that there is a My account link, let's enumerate that page! It's a login form! We can try to guess the administrator user's password! Like administrator:password Nope. It didn't work. Now, let's try to do a SQL injection to bypass the authentication! Imagine this is the login SQL statement: Since there is no protection against SQL injection, we can injection some malicious payloads in the username field! To login as administrator without the password, we can: Payload: New S

Documented artifact:
SELECT * FROM users WHERE username = 'administrator'-- -' AND password = ''

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/SQL-Injection/SQLi-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/SQL-Injection/SQLi-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
