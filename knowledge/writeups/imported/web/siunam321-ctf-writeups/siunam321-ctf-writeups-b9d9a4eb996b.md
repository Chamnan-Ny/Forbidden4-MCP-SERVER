# Exploiting XXE using external entities to retrieve files

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB6EDEAFD65E5D57`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/XXE-Injection/XXE-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XXE using external entities to retrieve files! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XXE using external entities to retrieve files! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting XXE using external entities to retrieve files and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

burpsuite, file

## Phases

### exploitation: Exploitation

Home page: Let's view one of those products' details: In here, we can see there is a Check stock button. Let's use Burp Suite to intercept the request: When we clicked that button, it'll send a POST request to /product/stock, with an XML data! Let's try to send an invalid XML data in the tag: As you can see, the response in reflected to us! Armed with that information, we can try to do an XXE injection! In here, we defined: The root element of the document is root (!DOCTYPE root) Then, inside th

Documented artifact:

    1
    1

**Expected:** output of /etc/passwd.

### exploitation: Exploitation (command 2)

Home page: Let's view one of those products' details: In here, we can see there is a Check stock button. Let's use Burp Suite to intercept the request: When we clicked that button, it'll send a POST request to /product/stock, with an XML data! Let's try to send an invalid XML data in the tag: As you can see, the response in reflected to us! Armed with that information, we can try to do an XXE injection! In here, we defined: The root element of the document is root (!DOCTYPE root) Then, inside th

Documented artifact:

 ]>

    &xxe;
    1

**Expected:** output of /etc/passwd.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/XXE-Injection/XXE-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
