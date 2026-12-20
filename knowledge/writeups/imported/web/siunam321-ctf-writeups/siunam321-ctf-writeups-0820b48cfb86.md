# Web cache poisoning with an unkeyed header

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3B16233855F3A16`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with an unkeyed header! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with an unkeyed header! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Web cache poisoning with an unkeyed header and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web server is using web cache. We can try to exploit web cache poisoning. View source page: In here, this imported JavaScript is weird to me, as the src attribute is referring to a domain. After some fumbling, I found that the web application accepts unkeyed X-Forwarded-Host HTTP header: Note: To prevent other users are being affected by our testing payload, we can use cache buster, which basically adding a random GET parameter. We can

Documented artifact:

**Expected:** we see that the web server is using web cache.

### exploitation: Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see that the web server is using web cache. We can try to exploit web cache poisoning. View source page: In here, this imported JavaScript is weird to me, as the src attribute is referring to a domain. After some fumbling, I found that the web application accepts unkeyed X-Forwarded-Host HTTP header: Note: To prevent other users are being affected by our testing payload, we can use cache buster, which basically adding a random GET parameter. We can

Documented artifact:
">

**Expected:** we see that the web server is using web cache.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
