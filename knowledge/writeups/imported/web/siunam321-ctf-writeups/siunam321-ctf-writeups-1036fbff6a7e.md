# Referer-based access control

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0751E39458F01087`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-13/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-13/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Referer-based access control! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Referer-based access control! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Referer-based access control and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Let's login as administrator to view the admin panel: In here, we can see an adminstrator level user can upgrade or downgrade a user's privilege. Let's try to upgrade a user privilege, and intercept that request via Burp Suite: When an administrator try to upgrade a user, it'll send a GET request to /admin-roles, with the parameter: username and action (upgrade/downgrade). Also, it includes a Referer HTTP header! Armed with above information, we can login as user wiener, and try to es

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-13/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-13/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
