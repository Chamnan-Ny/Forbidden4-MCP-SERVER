# File path traversal, traversal sequences stripped non-recursively

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9345DF1AFFC1F7D4`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Directory-Traversal/DT-3/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, traversal sequences stripped non-recursively! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: File path traversal, traversal sequences stripped non-recursively! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for File path traversal, traversal sequences stripped non-recursively and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

Home page: In previous labs, we found that there is a file path traversal vulnerability in the display of product images: In the background, it said: The application strips path traversal sequences from the user-supplied filename before using it. To bypass that, we can use nested traversal sequences, like ....//:

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Directory-Traversal/DT-3/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Directory-Traversal/DT-3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
