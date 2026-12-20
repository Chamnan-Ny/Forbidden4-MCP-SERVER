# Cookies picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD630356678ACA7B`
> Repository: url/picoctfsolutions-com-e15b050093
> Original path: https://picoctfsolutions.com/picoctf-2021-cookies
> Source: https://picoctfsolutions.com/picoctf-2021-cookies
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** picoCTF
**Difficulty:** 

## Description

Who doesn't love cookies? Find the best cookie at this web challenge. Setup Remote Navigate to the challenge URL and observe the cookie set by the server. bash

## Concept

Who doesn't love cookies? Find the best cookie at this web challenge. Setup Remote Navigate to the challenge URL and observe the cookie set by the server. bash

## Objective

Reproduce the documented solution for Cookies picoCTF 2021 Solution and recover the flag.

## Prerequisites

- Flask Session DecoderDecode Flask / itsdangerous session cookies. Splits payload, decompresses zlib, parses JSON, and verifies the HMAC signature when given the secret.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

curl

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Observe the name cookieObservationVisiting the site sets a cookie named 'name' holding a plain, unsigned integer. That integer is being used directly as a database lookup key, with no authentication or signature protecting it.When you visit the site, it sets a cookie named 'name' with an integer value (starting at 0). The server maps this integer to different items in its database. You need to find w

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-e15b050093`
- Path: `https://picoctfsolutions.com/picoctf-2021-cookies`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-cookies

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
