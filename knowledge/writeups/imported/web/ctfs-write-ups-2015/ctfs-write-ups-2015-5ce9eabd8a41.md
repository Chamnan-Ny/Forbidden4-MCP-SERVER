# Cyber Security Challenge 2015: OWASP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E18A8599F4FD6DB0`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/secure-coding/owasp/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/secure-coding/owasp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Secure Coding Points: 20 Description: To protect against for example XSS, OWASP offers a great library which helps you implement input validation. Find the library and report what default regex is used to validate filenames that are given as input.

## Concept

Category: Secure Coding Points: 20 Description: To protect against for example XSS, OWASP offers a great library which helps you implement input validation. Find the library and report what default regex is used to validate filenames that are given as input.

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: OWASP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

The solution lies in the ESAPI (The OWASP Enterprise Security API) Java repository:

Documented artifact:
Validator.FileName=^[a-zA-Z0-9!@#$%^&{}\\[\\]()_+\\-=,.~'` ]{1,255}$

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/secure-coding/owasp/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/secure-coding/owasp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
