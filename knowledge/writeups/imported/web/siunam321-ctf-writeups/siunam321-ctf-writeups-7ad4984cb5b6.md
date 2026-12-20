# Exploiting blind XXE to retrieve data via error messages

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2B2B97E3E0E6B7F2`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/XXE-Injection/XXE-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting blind XXE to retrieve data via error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting blind XXE to retrieve data via error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting blind XXE to retrieve data via error messages and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)
- Exploitation (command 3)

## Tools

file

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: As you can see, it does not display the result, which indicates that this is a blind XXE injection. To exploit that, we can trigger an XML parsing error, and the error message contains the sensitive data, like /etc/passwd. In the lab, we have an exploit server, which allows us to host a malicious external DTD: Our malici

Documented artifact:

    1
    1

### exploitation: Exploitation (command 2)

Home page: In the previous labs, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: As you can see, it does not display the result, which indicates that this is a blind XXE injection. To exploit that, we can trigger an XML parsing error, and the error message contains the sensitive data, like /etc/passwd. In the lab, we have an exploit server, which allows us to host a malicious external DTD: Our malici

Documented artifact:

    a
    1

### exploitation: Exploitation (command 3)

Home page: In the previous labs, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: As you can see, it does not display the result, which indicates that this is a blind XXE injection. To exploit that, we can trigger an XML parsing error, and the error message contains the sensitive data, like /etc/passwd. In the lab, we have an exploit server, which allows us to host a malicious external DTD: Our malici

Documented artifact:

">
%eval;
%error;

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/XXE-Injection/XXE-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
