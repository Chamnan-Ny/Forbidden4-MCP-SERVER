# Exploiting XXE to retrieve data by repurposing a local DTD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D365723274B2B297`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/XXE-Injection/XXE-9/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-9/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XXE to retrieve data by repurposing a local DTD! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XXE to retrieve data by repurposing a local DTD! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★★★☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting XXE to retrieve data by repurposing a local DTD and recover the flag.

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

Home page: In previous labs, we found that there is an XXE injection vulnerability in "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: However, it does not display the result, which indicates that this is a blind XXE injection. To exploit blind XXE injection, we could leverage a local DTD. But first, we need to locate a suitable DTD. To do so, we can enumerate local DTD files via: Let's try /usr/share/yelp/dtd/docbookx.dtd, which is a common DTD file in GNOME d

Documented artifact:

    1
    1

### exploitation: Exploitation (command 2)

Home page: In previous labs, we found that there is an XXE injection vulnerability in "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: However, it does not display the result, which indicates that this is a blind XXE injection. To exploit blind XXE injection, we could leverage a local DTD. But first, we need to locate a suitable DTD. To do so, we can enumerate local DTD files via: Let's try /usr/share/yelp/dtd/docbookx.dtd, which is a common DTD file in GNOME d

Documented artifact:

    a
    1

### exploitation: Exploitation (command 3)

Home page: In previous labs, we found that there is an XXE injection vulnerability in "Check stock" feature, which parses XML input. Original XML data: Invalid XML data: However, it does not display the result, which indicates that this is a blind XXE injection. To exploit blind XXE injection, we could leverage a local DTD. But first, we need to locate a suitable DTD. To do so, we can enumerate local DTD files via: Let's try /usr/share/yelp/dtd/docbookx.dtd, which is a common DTD file in GNOME d

Documented artifact:

 %local_dtd; ]>

    1
    1

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/XXE-Injection/XXE-9/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-9/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
