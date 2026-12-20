# Cookie Monster Secret Recipe picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51C744912A01FCCA`
> Repository: url/picoctfsolutions-com-627020525d
> Original path: https://picoctfsolutions.com/picoctf-2025-cookie-monster-secret-recipe
> Source: https://picoctfsolutions.com/picoctf-2025-cookie-monster-secret-recipe
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** picoCTF
**Difficulty:** 

## Description

Cookie Monster's login page sets a secret_recipe cookie that already contains the flag. Harvest the cookie and decode it from Base64. Setup Web Submit username=test, password=test (or any pair). The page accepts and sets cookies regardless, which proves auth isn't enforced. Open DevTools and copy the secret_recipe cookie value (Chrome/Edge: Application > Cookies; Firefox: Storage > Cookies; Safari: Develop > Web Inspector > Storage). URL-decoding gotcha: cookie values in DevTools are URL-encoded ( %20 , %3D ). URL-decode before Base64-decoding. One-liner: python3 -c 'import urllib.parse; print(urllib.parse.unquote(...))' . bash

## Concept

Cookie Monster's login page sets a secret_recipe cookie that already contains the flag. Harvest the cookie and decode it from Base64. Setup Web Submit username=test, password=test (or any pair). The page accepts and sets cookies regardless, which proves auth isn't enforced. Open DevTools and copy the secret_recipe cookie value (Chrome/Edge: Application > Cookies; Firefox: Storage > Cookies; Safari: Develop > Web Inspector > Storage). URL-decoding gotcha: cookie values in DevTools are URL-encoded ( %20 , %3D ). URL-decode before Base64-decoding. One-liner: python3 -c 'import urllib.parse; print(urllib.parse.unquote(...))' . bash

## Objective

Reproduce the documented solution for Cookie Monster Secret Recipe picoCTF 2025 Solution and recover the flag.

## Prerequisites

- Flask Session DecoderDecode Flask / itsdangerous session cookies. Splits payload, decompresses zlib, parses JSON, and verifies the HMAC signature when given the secret.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite, curl, python, cyberchef

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Dump the cookieObservationThe challenge names a secret_recipe cookie, and the login page sets cookies whatever credentials you give it. The flag is in a cookie value, not behind the login.Look for secret_recipe. Its value is Base64, often URL-encoded so the trailing == becomes %3D%3D. Substitute the %3D back to = (or feed through urllib.parse.unquote) before decoding.What didn't work firstTried: Look

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-627020525d`
- Path: `https://picoctfsolutions.com/picoctf-2025-cookie-monster-secret-recipe`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-cookie-monster-secret-recipe

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
