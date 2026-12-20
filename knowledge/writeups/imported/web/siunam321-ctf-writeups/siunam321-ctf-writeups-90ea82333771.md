# File path traversal, traversal sequences stripped with superfluous URL-decode

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-298F430115252AD5`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Directory-Traversal/DT-4/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, traversal sequences stripped with superfluous URL-decode! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, traversal sequences stripped with superfluous URL-decode! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for File path traversal, traversal sequences stripped with superfluous URL-decode and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file, cyberchef

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found that there is a file path traversal vulnerability in the display of product images: Also, in the lab background, it said: The application blocks input containing path traversal sequences. It then performs a URL-decode of the input before using it. To bypass that, we can use double URL encoding: To do so, I'll use CyberChef to do URL encoding: Now, we can use %252E%252E%252F as ../:

Documented artifact:
# Before URL encoded
/image?filename=../../../etc/passwd

# After double URL encoded
/image?filename=%252E%252E%252F%252E%252E%252F%252E%252E%252F/etc/passwd

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Directory-Traversal/DT-4/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-4/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
