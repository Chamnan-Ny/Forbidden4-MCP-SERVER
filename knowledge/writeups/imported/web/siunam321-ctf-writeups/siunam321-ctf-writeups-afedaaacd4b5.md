# Multistep clickjacking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7BF1CD91C379F40F`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Clickjacking/Clickjacking-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Clickjacking/Clickjacking-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Multistep clickjacking! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Multistep clickjacking! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Multistep clickjacking and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Login as user wiener: In here, we can delete our account. Let's craft a HTML file that fools the user into clicking the delete account button via Burp Suite's Clickbandit: Click "Start": Before click on the "Delete account", I'll turn on interception in Burp Suite, just in case we delete our account. Click "Delete account" button: In here, we can see there is a confirmation prompt. Let's click "Yes" button, and drop the request: Then click "Finish": After that, turn off transparency, and click "

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Clickjacking/Clickjacking-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Clickjacking/Clickjacking-5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
