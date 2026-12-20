# Robots

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E8AE56DB2D6B9AF`
> Repository: blackviking27/CTFs
> Original path: Ritsec 2021/Web/Robots_writeup.md
> Source: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/Ritsec%202021/Web/Robots_writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ritsec 2021
**Difficulty:** 

## Description

Visiting the website won't give you anything special but if you visit /robots you can see a list directories that are available to us. We can search for flag and we get this, /flag/UlN7UjBib3RzX2FyM19iNGR9. If you visit the url it gives 404 but we take the UlN7UjBib3RzX2FyM19iNGR9 and base64 decode it. we get the flag.

## Concept

Visiting the website won't give you anything special but if you visit /robots you can see a list directories that are available to us. We can search for flag and we get this, /flag/UlN7UjBib3RzX2FyM19iNGR9. If you visit the url it gives 404 but we take the UlN7UjBib3RzX2FyM19iNGR9 and base64 decode it. we get the flag.

## Objective

Reproduce the documented solution for Robots and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Visiting the website won't give you anything special but if you visit /robots you can see a list directories that are available to us. We can search for flag and we get this, /flag/UlN7UjBib3RzX2FyM19iNGR9. If you visit the url it gives 404 but we take the UlN7UjBib3RzX2FyM19iNGR9 and base64 decode it. we get the flag.

## Source

- Repository: `blackviking27/CTFs`
- Path: `Ritsec 2021/Web/Robots_writeup.md`
- Commit: `0d046ea37c80546455805106ad6c6e520049f9c9`
- URL: https://github.com/blackviking27/CTFs/blob/0d046ea37c80546455805106ad6c6e520049f9c9/Ritsec%202021/Web/Robots_writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
