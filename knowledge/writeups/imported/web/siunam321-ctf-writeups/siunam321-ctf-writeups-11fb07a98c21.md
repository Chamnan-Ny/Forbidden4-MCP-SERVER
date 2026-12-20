# File path traversal, traversal sequences blocked with absolute path bypass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CAC717D142A64435`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Directory-Traversal/DT-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, traversal sequences blocked with absolute path bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, traversal sequences blocked with absolute path bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for File path traversal, traversal sequences blocked with absolute path bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

Home page: In the previous lab, we found that there is a file path traversal vulnerability in the display of product images: This time however, the application blocks traversal sequences but treats the supplied filename as being relative to a default working directory. To bypass this, we can just provide the absolute path of the /etc/passwd:

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Directory-Traversal/DT-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
