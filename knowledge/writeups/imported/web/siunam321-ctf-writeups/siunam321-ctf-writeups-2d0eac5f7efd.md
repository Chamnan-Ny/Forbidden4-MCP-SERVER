# Exploiting blind XXE to exfiltrate data using a malicious external DTD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C14F087E0D4A5D32`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/XXE-Injection/XXE-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting blind XXE to exfiltrate data using a malicious external DTD! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting blind XXE to exfiltrate data using a malicious external DTD! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting blind XXE to exfiltrate data using a malicious external DTD and recover the flag.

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

Home page: In previous labs, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: As you can see, it doesn't display the response. Hence, this is a blind XXE injection. To exploit that, we can host a malicious DTD(Document Type Definition) to exfiltrate target data. Let's use the exploit server to host an external DTD file: Then, we can build our XXE payload: The above DTD will: Define an XML parameter en

Documented artifact:

    1
    1

### exploitation: Exploitation (command 2)

Home page: In previous labs, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: As you can see, it doesn't display the response. Hence, this is a blind XXE injection. To exploit that, we can host a malicious DTD(Document Type Definition) to exfiltrate target data. Let's use the exploit server to host an external DTD file: Then, we can build our XXE payload: The above DTD will: Define an XML parameter en

Documented artifact:

    a
    1

### exploitation: Exploitation (command 3)

Home page: In previous labs, we found that there is an XXE injection vulnerability in the "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: As you can see, it doesn't display the response. Hence, this is a blind XXE injection. To exploit that, we can host a malicious DTD(Document Type Definition) to exfiltrate target data. Let's use the exploit server to host an external DTD file: Then, we can build our XXE payload: The above DTD will: Define an XML parameter en

Documented artifact:

">
%eval;
%exfiltrate;

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/XXE-Injection/XXE-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-5/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
