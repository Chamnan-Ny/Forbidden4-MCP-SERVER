# URL-based access control can be circumvented

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07CF360A9495ED5F`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-10/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-10/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: URL-based access control can be circumvented! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: URL-based access control can be circumvented! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for URL-based access control can be circumvented and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: In here, we can there is an Admin panel. Let's try to access it: Hmm... Access denied. In the lab background, it said: The back-end application is built on a framework that supports the X-Original-URL header. With that said, we can use Burp Suite to intercept a GET request to /, and add the X-Original-URL HTTP header! Note: If you add the X-Original-URL in the second line, Burp Suite won't hang. Let's forward that request! This time, we see Not Found, which indicates that the back-end

**Expected:** we see Not Found, which indicates that the back-end is processing the X-Original-URL header!! Now, let's change the X-Original-URL value to /admin, and see what will happen: Yes!! We're successfully can see the admin panel.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-10/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-10/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
