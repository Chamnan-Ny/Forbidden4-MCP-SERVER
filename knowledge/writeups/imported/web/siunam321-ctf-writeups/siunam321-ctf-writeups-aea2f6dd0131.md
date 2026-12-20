# User ID controlled by request parameter with password disclosure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15D74AF3829E934E`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-8/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-8/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter with password disclosure! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: User ID controlled by request parameter with password disclosure! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for User ID controlled by request parameter with password disclosure and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: In the previous labs, we found that the My account link is supplying an id GET parameter: This time however, we also can see we can update our own password, and it's prefilled in a masked input. Hmm... Can we inspect that password? Cool, we can see our own password. How about using the My account link to view another user's password? Like administrator: To do so, I'll use Burp Suite's Repeater: Now, we can view administrator' password! bdxywccjia4y27fb9yty. Let's

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-8/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-8/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
