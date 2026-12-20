# User ID controlled by request parameter, with unpredictable user IDs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E107C2AC9A47AFF8`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter, with unpredictable user IDs! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter, with unpredictable user IDs! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for User ID controlled by request parameter, with unpredictable user IDs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: In the previous lab, we found that the My account link is supplying an id GET parameter, let's view the source again: This time, it's using an GUID(Globally Unique Identifier). Hmm... It seems like we couldn't guess another user... Let's explore this site: In the home page, we can view other people's posts: And you can see, it includes the author's name! Let's view the source again: Oh! We found carlos GUID: 2603c122-a7b8-4bda-b0eb-780b8fbc5016!! Now we can use h

Documented artifact:
carlos | 16 November 2022

**Expected:** [...]

    Home|
    My account|
    Log out|

[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
