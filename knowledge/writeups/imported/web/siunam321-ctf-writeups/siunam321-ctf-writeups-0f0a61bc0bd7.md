# Exploiting an API endpoint using documentation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3610024A4E9CA574`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/API-Testing/API-1/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/API-Testing/API-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting an API endpoint using documentation! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Exploiting an API endpoint using documentation! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Exploiting an API endpoint using documentation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

burpsuite

## Phases

### enumeration: Enumeration

Home page: In here, we can click the "My account" link to login as user wiener: After logging in, we can update our email address by submitting a form. Let's update it! Burp Suite HTTP history: When we clicked the "Update email" button, it'll send a PATCH request to /api/user/wiener with a JSON data. Since the web application uses API (Application Programming Interfaces) to interact with the backend, we can now do some API testing! To start API testing, we first need to find out as much informat

Documented artifact:
GET /api/books HTTP/1.1
Host: example.com

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/API-Testing/API-1/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/API-Testing/API-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
