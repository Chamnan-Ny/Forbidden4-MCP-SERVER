# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69449DBE504F9F6A`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Clickjacking/Clickjacking-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Clickjacking/Clickjacking-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic clickjacking with CSRF token protection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Basic clickjacking with CSRF token protection! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Phases

### exploitation: Exploitation

Login as user wiener: In here, we can update our email and delete account. View source page: Also, they're using a CSRF token try to prevent CSRF attack. Now, let's build a hidden

Documented artifact:
Your username is: wiener

### exploitation: Exploitation (command 2)

Login as user wiener: In here, we can update our email and delete account. View source page: Also, they're using a CSRF token try to prevent CSRF attack. Now, let's build a hidden

Documented artifact:

**Then, host it on the exploit server, and deliver to victim:**

We did it!

# What we've learned:

1. Basic clickjacking with CSRF token protection

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Clickjacking/Clickjacking-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Clickjacking/Clickjacking-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
