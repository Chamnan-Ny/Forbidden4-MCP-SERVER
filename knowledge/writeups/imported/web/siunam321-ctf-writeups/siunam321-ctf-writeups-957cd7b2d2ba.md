# Method-based access control can be circumvented

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-095235EC0F4A9F0C`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-11/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-11/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Method-based access control can be circumvented! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Method-based access control can be circumvented! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Method-based access control can be circumvented and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Home page: Let's view the admin panel! In here, administrator can upgrade or downgrade a user. When we try to upgrade a user: It's sending a POST request to /admin-roles, and with the username and action. Now, let's log out and login as user wiener to do vertical privilege escalation! Now, what if I intercept a request, modify the location to /admin-roles? As you can see, looks like we can access /admin-roles when we're sending a GET request to /admin-roles without any parameters. How about POST

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-11/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-11/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
