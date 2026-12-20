# JaWT Scratchpad picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED6682F19025904C`
> Repository: url/picoctfsolutions-com-fdb9518ba6
> Original path: https://picoctfsolutions.com/picoctf-2019-jawt-scratchpad
> Source: https://picoctfsolutions.com/picoctf-2019-jawt-scratchpad
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Use the JaWT Scratchpad application. The admin user has the flag.

## Concept

Use the JaWT Scratchpad application. The admin user has the flag.

## Objective

Reproduce the documented solution for JaWT Scratchpad picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, python, strings, file, hashcat, john, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Log in and capture the JWTObservationThe challenge is named 'JaWT Scratchpad' and the description says the admin user holds the flag. So the app authenticates with JSON Web Tokens, and capturing our own token after login shows the structure we need to forge.Register or log in as any user (e.g., 'guest'). After login, inspect your cookies in browser DevTools. You will find a JWT (JSON Web Token) cooki

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-fdb9518ba6`
- Path: `https://picoctfsolutions.com/picoctf-2019-jawt-scratchpad`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-jawt-scratchpad

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
