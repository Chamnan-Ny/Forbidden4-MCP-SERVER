# File path traversal, validation of start of path

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8428E2E2D3DD9109`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Directory-Traversal/DT-5/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-5/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, validation of file extension with null byte bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, validation of file extension with null byte bypass! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for File path traversal, validation of file extension with null byte bypass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

Home page: In the previous labs, we found that there is a file path trvaersal vulnerability in the display of product images: Also, in the lab background, it said: The application transmits the full file path via a request parameter, and validates that the supplied path starts with the expected folder. To bypass that, we must go back to the / root file system:

```bash
/image?filename=/var/www/images/../../../etc/passwd
```

### exploitation: Exploitation

Home page: In the previous labs, we found that there is a file path traversal vulnerability in the display of product images: Also, in the lab background, it said: The application validates that the supplied filename ends with the expected file extension. To bypass that, we can use a null byte(%00) to remove the file extension:

```bash
/image?filename=../../../etc/passwd%00.png
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Directory-Traversal/DT-5/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-5/README.md
- Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
