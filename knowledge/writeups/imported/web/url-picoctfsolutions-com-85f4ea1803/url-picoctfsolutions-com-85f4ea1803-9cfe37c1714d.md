# Power Cookie picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-080B36CFD5408BF2`
> Repository: url/picoctfsolutions-com-85f4ea1803
> Original path: https://picoctfsolutions.com/picoctf-2022-power-cookie
> Source: https://picoctfsolutions.com/picoctf-2022-power-cookie
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** picoCTF
**Difficulty:** 

## Description

The site sets an isAdmin cookie to 0 when you continue as guest. Flip it to 1 and reload /check.php to see the flag. Setup Web Click “Continue as guest” to set the cookie or create it manually in DevTools. Open the browser’s storage view, change isAdmin from 0 to 1. Refresh /check.php ; the server now treats you as admin and prints the flag.

## Concept

The site sets an isAdmin cookie to 0 when you continue as guest. Flip it to 1 and reload /check.php to see the flag. Setup Web Click “Continue as guest” to set the cookie or create it manually in DevTools. Open the browser’s storage view, change isAdmin from 0 to 1. Refresh /check.php ; the server now treats you as admin and prints the flag.

## Objective

Reproduce the documented solution for Power Cookie picoCTF 2022 Solution and recover the flag.

## Prerequisites

- Flask Session DecoderDecode Flask / itsdangerous session cookies. Splits payload, decompresses zlib, parses JSON, and verifies the HMAC signature when given the secret.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

burpsuite, curl, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Inspect the JavaScriptObservationThe site offers a continue-as-guest button and the description mentions an isAdmin cookie. Read the page source, or DevTools, to confirm the cookie's name and starting value before tampering with it.The main page shows the onclick handler that creates isAdmin=0, so you know which cookie name to modify.What didn't work firstTried: Opening the Elements panel in DevTools

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-85f4ea1803`
- Path: `https://picoctfsolutions.com/picoctf-2022-power-cookie`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-power-cookie

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
