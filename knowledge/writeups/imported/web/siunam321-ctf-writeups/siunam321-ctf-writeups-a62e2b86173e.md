# Source code disclosure via backup files

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB7159ADC0B5C1B2`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Information-Disclosure/ID-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Information-Disclosure/ID-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Information disclosure in error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Information disclosure in error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Source code disclosure via backup files and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

curl, wget, file

## Phases

### exploitation: Exploitation

Home page: In robots.txt, I found something interesting: robots.txt is a plaintext file that let robots(crawlers) know which page shouldn't be indexed. Let's go there: Found a backup file! ProductTemplate.java.bak. We can download it via wget: This random string looks like the password for the PostgresSQL database!

Documented artifact:
┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Information-Disclosure/ID-3]
└─# curl https://0a130056031f083bc036cc3700250088.web-security-academy.net/robots.txt             
User-agent: *
Disallow: /backup

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/Information-Disclosure/ID-3]
└─# wget https://0a130056031f083bc036cc3700250088.web-security-academy.net/backup/ProductTemplate.java.bak

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Information-Disclosure/ID-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Information-Disclosure/ID-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
