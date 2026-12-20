# Exploiting XXE to perform SSRF attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7FF5E78CA6645EF8`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/XXE-Injection/XXE-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XXE to perform SSRF attacks! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XXE to perform SSRF attacks! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting XXE to perform SSRF attacks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Phases

### exploitation: Exploitation

Home page: In the previous lab, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input and returns any unexpected values in the response. Original XML data: Invalid XML data: In XML, we can define an enternal entity and using keyword SYSTEM to make a request to any URL: Let's try to send that XXE payload: Hmm... latest? After looking at the AWS's EC2 documentation, we can retrieve security credentials via: Let's modify our payload's URL! Found

Documented artifact:

    1
    1

**Expected:** returns any unexpected values in the response.

### exploitation: Exploitation (command 2)

Home page: In the previous lab, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input and returns any unexpected values in the response. Original XML data: Invalid XML data: In XML, we can define an enternal entity and using keyword SYSTEM to make a request to any URL: Let's try to send that XXE payload: Hmm... latest? After looking at the AWS's EC2 documentation, we can retrieve security credentials via: Let's modify our payload's URL! Found

Documented artifact:

    a
    1

**Expected:** returns any unexpected values in the response.

### exploitation: Exploitation (command 3)

Home page: In the previous lab, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input and returns any unexpected values in the response. Original XML data: Invalid XML data: In XML, we can define an enternal entity and using keyword SYSTEM to make a request to any URL: Let's try to send that XXE payload: Hmm... latest? After looking at the AWS's EC2 documentation, we can retrieve security credentials via: Let's modify our payload's URL! Found

Documented artifact:

 ]>

    &xxe;
    1

**Expected:** returns any unexpected values in the response.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/XXE-Injection/XXE-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
