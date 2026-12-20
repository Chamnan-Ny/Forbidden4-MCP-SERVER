# User role can be modified in user profile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AECCE773893B8F0E`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User role can be modified in user profile! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User role can be modified in user profile! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for User role can be modified in user profile and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: In here, we can Update email. Let's intercept that request in Burp Suite's Repeater! It's sending a POST request to /my-account/change-email, and contain a JSON data with our supplied email address. Also, when we send the POST request, we can see the response is: Hmm... What if I set the roleid to 2?? Which is suppose to be user administrator! Now, let's try to go to the admin panel (/admin): We can access the admin panel!! Let's delete user carlos!!

Documented artifact:
{
  "username": "wiener",
  "email": "wiener@normal-user.net",
  "apikey": "Qvbkfk3gByoLDZrgkvPw43om5BsJC7nz",
  "roleid": 1
}

### exploitation: Exploitation (command 2)

Home page: Login as user wiener: In here, we can Update email. Let's intercept that request in Burp Suite's Repeater! It's sending a POST request to /my-account/change-email, and contain a JSON data with our supplied email address. Also, when we send the POST request, we can see the response is: Hmm... What if I set the roleid to 2?? Which is suppose to be user administrator! Now, let's try to go to the admin panel (/admin): We can access the admin panel!! Let's delete user carlos!!

Documented artifact:
{
  "email":"wiener@normal-user.net",
  "roleid": 2
}

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
