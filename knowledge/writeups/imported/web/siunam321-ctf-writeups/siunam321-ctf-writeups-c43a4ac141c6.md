# Flawed enforcement of business rules

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D33E86D82BE2EB74`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Flawed enforcement of business rules! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Flawed enforcement of business rules! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Flawed enforcement of business rules and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: In here, we can see that there is a code: NEWCUST5. Let's try to buy the leather jacket: Then go to /cart page: Now, let's try to apply the NEWCUST5 coupon: Now the total price is reduced by 5 dollars! Hmm... What if we can apply infinite amount of that coupon?? Well, we can't do that. Let's remove that item from our cart. After poking around the web site, I found that there is a newsletter subscription: Let's try to sign up! We have 1 more coupon! SIGNUP30 Hmm..

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Business-Logic-Vulnerabilities/BLV-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
