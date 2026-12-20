# Web cache poisoning with an unkeyed cookie

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A2CFB82BA346E2D8`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Web-Cache-Poisoning/Cache-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with an unkeyed cookie! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Web cache poisoning with an unkeyed cookie! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Web cache poisoning with an unkeyed cookie and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Burp Suite HTTP history: In here, we see that the web application is using caches to cache the web content. View source page: We also see that there is a JavaScript code. In the second request, it'll set a new cookie called fehost, with the value of frontend in the above JavaScript code. Now, let's test if can we control the frontend key's value by modifying the fehost cookie: Note: To prevent other users are being affected by our testing payload, we can use cache buster, which basica

**Expected:** [...]

    data = {
        "host":"0a1d00f203641c33c0c9181100f000ca.web-security-academy.net",
        "path":"/",
        "frontend":"prod-cache-01"
    }

[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Web-Cache-Poisoning/Cache-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Web-Cache-Poisoning/Cache-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
