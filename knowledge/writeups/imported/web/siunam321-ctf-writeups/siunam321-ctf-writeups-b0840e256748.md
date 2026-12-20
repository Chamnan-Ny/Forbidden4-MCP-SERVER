# Password reset broken logic

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD266DCBD6A48207`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Authentication/Auth-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Authentication/Auth-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Password reset broken logic! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Password reset broken logic! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Password reset broken logic and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Login page: In here, we can see that there is a forgot password link: Let's try to reset user wiener password: <REDACTED_SECRET> client: Let's click that link to reset password: <REDACTED_SECRET> Let's submit a password and intercept the request via Burp Suite: When we clicked the submit button, it'll send a POST request to /forgot-password, with parameter temp-forgot-password-token, username, new-password-1, and new-password-2. Hmm... What if I change the username value to carlos? We're user carlos! The ap

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Authentication/Auth-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Authentication/Auth-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
