# Break In 2017 - Wild Card Entry!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31C21307126FADBE`
> Repository: ctfs/write-ups-2017
> Original path: breakin-ctf-2017/web/Wild-Card-Entry!/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/web/Wild-Card-Entry!/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Breakin CTF 2017
**Difficulty:** 

## Description

by ironmaniiith The given link redirects you to a page where when you enter the name of Saumya's friend, give you the details of that particular friend after retrieving it from database. You have to perform an SQL Injection here in order to get the name of a the required table which contains the further detail to solve the question. We had delibrately enabled execution of multiple queries in this. Hence when you submit the query: Now just enter the query Now when you visit the link obtained after SQL Injection, you get a phpMyAdmin page. Interestingly when you enter the above credentials (username and password), you get an unusual error of "Access denied!". Here we had manually disabled the

## Concept

by ironmaniiith The given link redirects you to a page where when you enter the name of Saumya's friend, give you the details of that particular friend after retrieving it from database. You have to perform an SQL Injection here in order to get the name of a the required table which contains the further detail to solve the question. We had delibrately enabled execution of multiple queries in this. Hence when you submit the query: Now just enter the query Now when you visit the link obtained after SQL Injection, you get a phpMyAdmin page. Interestingly when you enter the above credentials (username and password), you get an unusual error of "Access denied!". Here we had manually disabled the

## Objective

Reproduce the documented solution for Break In 2017 - Wild Card Entry! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Phases

### analysis: Write-up

by ironmaniiith The given link redirects you to a page where when you enter the name of Saumya's friend, give you the details of that particular friend after retrieving it from database. You have to perform an SQL Injection here in order to get the name of a the required table which contains the further detail to solve the question. We had delibrately enabled execution of multiple queries in this. Hence when you submit the query: Now just enter the query Now when you visit the link obtained afte

Documented artifact:
"; show tables;

### analysis: Write-up (command 2)

by ironmaniiith The given link redirects you to a page where when you enter the name of Saumya's friend, give you the details of that particular friend after retrieving it from database. You have to perform an SQL Injection here in order to get the name of a the required table which contains the further detail to solve the question. We had delibrately enabled execution of multiple queries in this. Hence when you submit the query: Now just enter the query Now when you visit the link obtained afte

Documented artifact:
"; describe credentials; select * from credentials;

### analysis: Write-up (command 3)

by ironmaniiith The given link redirects you to a page where when you enter the name of Saumya's friend, give you the details of that particular friend after retrieving it from database. You have to perform an SQL Injection here in order to get the name of a the required table which contains the further detail to solve the question. We had delibrately enabled execution of multiple queries in this. Hence when you submit the query: Now just enter the query Now when you visit the link obtained afte

Documented artifact:
username varchar(80) YES
password varchar(80) YES
linktourl varchar(80) YES

root
a64ff1355b8b40f76bc265659eaf680e
https://felicity.iiit.ac.in/contest/extra/phpmyadmin/

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `breakin-ctf-2017/web/Wild-Card-Entry!/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/breakin-ctf-2017/web/Wild-Card-Entry!/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
