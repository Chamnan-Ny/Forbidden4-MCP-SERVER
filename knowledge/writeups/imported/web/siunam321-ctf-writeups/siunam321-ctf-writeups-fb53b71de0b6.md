# Information disclosure on debug page

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1A26D541C55AB4A`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/Information-Disclosure/ID-2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Information-Disclosure/ID-2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Information disclosure in error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Information disclosure in error messages! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Information disclosure on debug page and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Home page: Let's view the source page! Oh look! We found an interesting HTML comment tag! Which is an tag that pointing to PHP info page! Let's go there: In the Environment session, we found a SECRET_KEY!

Documented artifact:

Debug -->

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/Information-Disclosure/ID-2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/Information-Disclosure/ID-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
