# Most Cookies picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B5D4E84C41CC6C5`
> Repository: url/picoctfsolutions-com-c6c19bbe07
> Original path: https://picoctfsolutions.com/picoctf-2021-most-cookies
> Source: https://picoctfsolutions.com/picoctf-2021-most-cookies
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** picoCTF
**Difficulty:** 

## Description

Mmm, I wonder what's inside this cookie. The server is baked with Flask. Setup Remote Navigate to the challenge URL and log in to obtain a session cookie. Confirm flask-unsign is installed before brute-forcing. bash bash

## Concept

Mmm, I wonder what's inside this cookie. The server is baked with Flask. Setup Remote Navigate to the challenge URL and log in to obtain a session cookie. Confirm flask-unsign is installed before brute-forcing. bash bash

## Objective

Reproduce the documented solution for Most Cookies picoCTF 2021 Solution and recover the flag.

## Prerequisites

- Flask Session DecoderDecode Flask / itsdangerous session cookies. Splits payload, decompresses zlib, parses JSON, and verifies the HMAC signature when given the secret.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite, curl, python

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Capture the Flask session cookieObservationThe description says the server is baked with Flask, so authentication rests on Flask's signed session cookies. Inspecting the raw cookie value reveals the payload structure and the field names that control access.Log in to the site (any username works). Open DevTools > Application > Cookies and copy the 'session' cookie. A captured value looks like a base64

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-c6c19bbe07`
- Path: `https://picoctfsolutions.com/picoctf-2021-most-cookies`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-most-cookies

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
