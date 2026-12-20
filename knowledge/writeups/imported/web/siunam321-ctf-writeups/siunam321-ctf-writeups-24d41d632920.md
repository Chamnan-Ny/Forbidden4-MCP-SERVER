# User ID controlled by request parameter with data leakage in redirect

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C4DBBA97A7D8B312`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-7/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-7/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter with data leakage in redirect! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter with data leakage in redirect! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for User ID controlled by request parameter with data leakage in redirect and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: In the previous labs, we found that the My account link is supplying an id GET parameter: What if I change the id value to user carlos? Hmm... It's redirecting me to /login... How about I do that in Burp Suite Repeater?? Oh!! We found user carlos API key!

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-7/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-7/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
