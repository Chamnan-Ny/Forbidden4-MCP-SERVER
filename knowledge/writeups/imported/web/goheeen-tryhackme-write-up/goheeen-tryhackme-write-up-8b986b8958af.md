# OWASP Top 10

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53320F880534E99D`
> Repository: GohEeEn/TryHackMe-Write-Up
> Original path: OWASP_TOP_10/README.md
> Source: https://github.com/GohEeEn/TryHackMe-Write-Up/blob/7cdb35f8e325d6bab1fec3912b81348ce6f0aebc/OWASP_TOP_10/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Look into the web application source code for each directory/page, which can be done by Ctrl + u (Firefox). You need to find the name of a certain hidden directory in a code comment 2. It is a SQLite file, check the file extension 3. Using commands in walkthrough to find a DB entry with username admin 4. Online password cracking site given in the walkthrough is efficient

## Concept

1. Look into the web application source code for each directory/page, which can be done by Ctrl + u (Firefox). You need to find the name of a certain hidden directory in a code comment 2. It is a SQLite file, check the file extension 3. Using commands in walkthrough to find a DB entry with username admin 4. Online password cracking site given in the walkthrough is efficient

## Objective

Reproduce the documented solution for OWASP Top 10 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploiting components with known vulnerabilities (Practical)
- Recon Bonus

## Tools

burpsuite, python, file, hydra

## Phases

### exploitation: Exploiting components with known vulnerabilities (Practical)

First thing to do to exploit a web application is to recon the information about it, eg. what kind of platform is used to built this web application Seems like it is developed with projectworlds. Also, based on the given hint "check for recent unauthenticated bookstore app rce's", I did the following search query : This is the target exploit documentation we are looking for : Download the exploit and launch it with URL in the correct format (), else error will be returned and reverse shell faile

### recon: Recon Bonus

Previously I mention I was using the wrong URL format for executing the exploitation, and I have done further recon about this web application. What have I done first is to brute-force application subdirectories to find out hidden path with dirsearch After several checking and I got a SQL database file from path /database with hardcoded admin account credential, that will allows you to login with admin account and find out how this exploitation is done From the exploitation source code, we can s

## Source

- Repository: `GohEeEn/TryHackMe-Write-Up`
- Path: `OWASP_TOP_10/README.md`
- Commit: `7cdb35f8e325d6bab1fec3912b81348ce6f0aebc`
- URL: https://github.com/GohEeEn/TryHackMe-Write-Up/blob/7cdb35f8e325d6bab1fec3912b81348ce6f0aebc/OWASP_TOP_10/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
