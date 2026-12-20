# Multi-step process with no access control on one step

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-435DBFEC58DE1BFB`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Access-Control/AC-12/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-12/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Multi-step process with no access control on one step! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Multi-step process with no access control on one step! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Multi-step process with no access control on one step and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

Home page: Let's login as administrator to view the admin panel! In here, administrator can upgrade or downgrade a user's privilege. Let's try to upgrade and downgrade a user's privilege, and intercept the request via Burp Suite: When administrator try to upgrade a user, it'll send a POST request to /admin-roles, with parameter: username and action (upgrade/downgrade). After sending a POST request, a confirm page will be prompt: If we click Yes, it'll send a POST request again: However, this tim

**Expected:** we see 1 more parameter: confirmed is set to true.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Access-Control/AC-12/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Access-Control/AC-12/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
