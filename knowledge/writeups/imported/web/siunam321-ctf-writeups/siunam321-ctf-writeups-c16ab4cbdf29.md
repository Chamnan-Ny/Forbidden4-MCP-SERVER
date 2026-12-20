# Exploiting XInclude to retrieve files

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DAA81BDD8BD980B7`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/XXE-Injection/XXE-7/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-7/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XInclude to retrieve files! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XInclude to retrieve files! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting XInclude to retrieve files and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

file

## Phases

### exploitation: Exploitation

Home page: In previous labs, we found that there is an XXE vulnerability in the "Check stock" feature. This time however, we don't see any XML data. Now, in some applications, they will receive client-submitted data, embed it on the server-side into an XML document, and then parse the document. If the user input is not sanitized very well, it might vulnerable to XXE injection, but using XInclude. XInclude is a part of the XML specification that allows an XML document to be built from sub-documen

Documented artifact:

### exploitation: Exploitation (command 2)

Home page: In previous labs, we found that there is an XXE vulnerability in the "Check stock" feature. This time however, we don't see any XML data. Now, in some applications, they will receive client-submitted data, embed it on the server-side into an XML document, and then parse the document. If the user input is not sanitized very well, it might vulnerable to XXE injection, but using XInclude. XInclude is a part of the XML specification that allows an XML document to be built from sub-documen

Documented artifact:
productId= &storeId=1

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/XXE-Injection/XXE-7/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-7/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
