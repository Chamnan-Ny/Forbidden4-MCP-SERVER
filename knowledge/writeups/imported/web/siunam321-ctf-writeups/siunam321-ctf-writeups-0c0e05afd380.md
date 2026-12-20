# Exploiting path mapping for web cache deception

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-693DAC1336D5E947`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Deception/WCD-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Deception/WCD-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting path delimiters for web cache deception! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting path delimiters for web cache deception! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting path delimiters for web cache deception and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite, strings, file

## Phases

### exploitation: Exploitation

Armed with above information, we can perform the following actions to steal user carlos's API key: 1. Trick the victim to go to /my-account/anything.js to cache the API key response 2. We, attacker, go to /my-account/anything.js to steal the cached API key To test this, we can first go to /my-account/anything.js?cachebuster=1: Note: The cachebuster parameter is for testing purposes. Then, remove our Cookie request header, and send the request again: Nice! It's being cached! To get carlos's API k

**Expected:** HTTP/1.1 301 Moved Permanently
Location: https://0ae600f20459e42280d7308a00d000fd.web-security-academy.net/my-account/anything.js

### exploitation: Exploitation

Armed with the above information, we can steal carlos's API key via: 1. Trick the victim to visit /my-account;foobar.js to cache the API key response 2. We, attacker, go to /my-account;foobar.js to get the cached response We can try to test this: Note: The cachebuster parameter is for testing purposes. Then, before the cache expired, remove the Cookie request header and send the request again: Nice! Now we can go to our exploit server, and change the response header to this: Then click button "D

Documented artifact:
GET /my-account;foobar.js HTTP/2
Host: 0a2f00fa047523c9809db26c00c4003d.web-security-academy.net

**Expected:** HTTP/1.1 301 Moved Permanently
Location: https://0a2f00fa047523c9809db26c00c4003d.web-security-academy.net/my-account;foobar.js

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Deception/WCD-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Deception/WCD-1/README.md
- Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Deception/WCD-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
