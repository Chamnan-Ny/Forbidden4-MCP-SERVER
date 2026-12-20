# More Cookies picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9D424E9CB5DB5440`
> Repository: url/picoctfsolutions-com-2e0b73b06e
> Original path: https://picoctfsolutions.com/picoctf-2021-more-cookies
> Source: https://picoctfsolutions.com/picoctf-2021-more-cookies
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

I forgot Cookies can Be modified Client-side! Edit the cookies to log in as admin. The cookie contains an encrypted value - but the encryption mode is vulnerable. Setup Open the challenge URL in your browser and inspect the cookies with DevTools.

## Concept

I forgot Cookies can Be modified Client-side! Edit the cookies to log in as admin. The cookie contains an encrypted value - but the encryption mode is vulnerable. Setup Open the challenge URL in your browser and inspect the cookies with DevTools.

## Objective

Reproduce the documented solution for More Cookies picoCTF 2021 Solution and recover the flag.

## Prerequisites

- Flask Session DecoderDecode Flask / itsdangerous session cookies. Splits payload, decompresses zlib, parses JSON, and verifies the HMAC signature when given the secret.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite, python, cyberchef

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Companion reading: Cookies and JWTs in CTFs explains client-side session-token tampering, and AES for CTF covers the CBC mode (and its bit-flipping flaw) used here. 1. Step 1Inspect the auth cookieObservationThe description says the cookie holds an encrypted value and that the client can modify it. So inspect the cookie in DevTools and decode its base64 to see the ciphertext structure underneath.Open browser

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-2e0b73b06e`
- Path: `https://picoctfsolutions.com/picoctf-2021-more-cookies`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-more-cookies

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
