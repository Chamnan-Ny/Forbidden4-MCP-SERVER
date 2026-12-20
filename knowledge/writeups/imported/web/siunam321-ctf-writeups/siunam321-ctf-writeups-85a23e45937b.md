# Clickjacking with form input data prefilled from a URL parameter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D8A55CF4B23F2D7`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Clickjacking/Clickjacking-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Clickjacking/Clickjacking-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `csrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Clickjacking with form input data prefilled from a URL parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Clickjacking with form input data prefilled from a URL parameter! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Clickjacking with form input data prefilled from a URL parameter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Login as user wiener: In the previous lab, we successfully deleted victim's account when he/she clicked our "Click me" decoy. This time, we need to update victim's email address. First, we can prepopulating our evil email address via providing a GET parameter: Then, we can craft a fake website that tricks people to click on the "Update email" button. However, instead of crafting it manually, we can use Burp Suite's Clickbandit: Copy Clickbandit to clipboard: Paste it to developer tool: Click "St

```bash
/my-account?email=evil@attacker.com
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Clickjacking/Clickjacking-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Clickjacking/Clickjacking-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
