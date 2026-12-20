# User role controlled by request parameter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1EA16D8B33E787BE`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User role controlled by request parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User role controlled by request parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for User role controlled by request parameter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: In the lab background, it said: This lab has an admin panel at /admin, which identifies administrators using a forgeable cookie. Let's view our cookies! As you can see, there is a cookie called Admin, and it's value is false. Hmm... What if I change the value to true?? Will I become an administrator?? Now let's go to the admin panel at /admin: I'm allowed to go to the admin panel! Let's delete user carlos!

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
