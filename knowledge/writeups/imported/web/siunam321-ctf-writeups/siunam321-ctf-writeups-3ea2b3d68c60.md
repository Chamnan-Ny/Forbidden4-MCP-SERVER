# URL normalization

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38F20A098AC20973`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-9/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-9/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: URL normalization! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: URL normalization! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for URL normalization and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Let's try to go to an non-existence path: As you can see, our provided path is reflected to the web page! Let's try to inject an XSS payload: Hmm... It doesn't work, as the payload is URL encoded... This is because modern browsers typically URL-encode the necessary characters when sending the request, and the server doesn't decode them. The response that the intended victim rece

Documented artifact:
/doesnt-existalert(1)

**Expected:** we see that the web application is using caches to cache the web content.

### exploitation: Exploitation (command 2)

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. Let's try to go to an non-existence path: As you can see, our provided path is reflected to the web page! Let's try to inject an XSS payload: Hmm... It doesn't work, as the payload is URL encoded... This is because modern browsers typically URL-encode the necessary characters when sending the request, and the server doesn't decode them. The response that the intended victim rece

Documented artifact:
GET /doesnt-existalert(1)
GET /doesnt-exist%3C/p%3E%3Cscript%3Ealert(1)%3C/script%3E

**Expected:** we see that the web application is using caches to cache the web content.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-9/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-9/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
