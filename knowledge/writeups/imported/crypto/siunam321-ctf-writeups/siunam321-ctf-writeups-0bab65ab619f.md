# Exploiting time-sensitive vulnerabilities

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-93653CFAD296A854`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Race-Conditions/Race-Conditions-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Race-Conditions/Race-Conditions-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting time-sensitive vulnerabilities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting time-sensitive vulnerabilities! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting time-sensitive vulnerabilities and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

burpsuite, strings

## Phases

### enumeration: Enumeration

Home page: In this web application, we can read different blog posts. Login page: What's that "Forgot password?" link? We can reset a user's password! Let's try wiener first and see what will happen: Burp Suite HTTP history: When we clicked the "Submit" button, it'll send a POST request to /forgot-password with csrf and username parameter. Email client: We can go to the reset password endpoint to enter our new password! Reset password endpoint /forgot-password?user=&token=. Let's go there! In he

**Expected:** ┌[siunam♥Mercury]-(~/ctf/Portswigger-Labs)-[2023.09.25|14:15:54(HKT)]
└> hashid '38b7357daa3f78c8f607dd539a06a2a1ecdc96df'
Analyzing '38b7357daa3f78c8f607dd539a06a2a1ecdc96df'
[+] SHA-1 
[+] Double SHA-1 
[+] RIPEMD-160 
[+] Haval-160 
[+] Tiger-160 
[+] HAS-160 
[+] LinkedIn 
[+] Skein-256(160) 
[+] Skein-512(160)

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Race-Conditions/Race-Conditions-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Race-Conditions/Race-Conditions-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
