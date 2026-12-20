# No FA picoCTF 2026 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22F8698482D69F0E`
> Repository: url/picoctfsolutions-com-5b1b9cde34
> Original path: https://picoctfsolutions.com/picoctf-2026-no-fa
> Source: https://picoctfsolutions.com/picoctf-2026-no-fa
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Seems like some data has been leaked! Can you get the flag? Setup Launch the challenge instance and open the web application. The site appears to have a login protected by two-factor authentication (2FA/OTP).

## Concept

Seems like some data has been leaked! Can you get the flag? Setup Launch the challenge instance and open the web application. The site appears to have a login protected by two-factor authentication (2FA/OTP).

## Objective

Reproduce the documented solution for No FA picoCTF 2026 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

sqlmap, curl, python, strings, file, hashcat, john

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Dump the SQLite database and crack the admin SHA-256 hashObservationThe challenge ships the application source and a SQLite database, and the users table holds SHA-256 password hashes. Dump it and run the admin hash through an offline cracker.Download the application code and the SQLite database. Dump the database with sqlite3 to find the admin's SHA-256 hash. Paste it into CrackStation - the passwor

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-5b1b9cde34`
- Path: `https://picoctfsolutions.com/picoctf-2026-no-fa`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-no-fa

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
