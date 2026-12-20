# Exploiting XXE via image file upload

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87AD9CE472262D6D`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/XXE-Injection/XXE-8/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-8/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XXE via image file upload! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting XXE via image file upload! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting XXE via image file upload and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

file

## Phases

### exploitation: Exploitation

Home page: Post page: In the comment section, we can upload an avatar. Also, in the lab's background it tells us it uses the Apache Batik library to process avatar image files. So, it's clear that we can upload an SVG image, which can be used to exploit XXE injection. Note: SVG(Scalable Vector Graphics) image format uses XML. Armed with above information, we can craft an SVG image that contains an XXE payload. According to the blog from the above image, we can craft an XXE payload inside an SVG

Documented artifact:
 ]>&xxe;

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/XXE-Injection/XXE-8/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/XXE-Injection/XXE-8/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
