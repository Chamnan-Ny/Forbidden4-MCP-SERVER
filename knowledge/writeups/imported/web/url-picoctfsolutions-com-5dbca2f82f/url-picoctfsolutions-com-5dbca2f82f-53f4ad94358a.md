# Fool the Lockout picoCTF 2026 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B9ACC2618746A9AC`
> Repository: url/picoctfsolutions-com-5dbca2f82f
> Original path: https://picoctfsolutions.com/picoctf-2026-fool-the-lockout
> Source: https://picoctfsolutions.com/picoctf-2026-fool-the-lockout
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

Your friend is building a simple website with a login page. To stop brute forcing and credential stuffing, they've added an IP-based rate limit. Can you bypass the rate limit, log in, and capture the flag? Setup Launch the challenge instance and open the login page. You'll need a wordlist of credentials - a credential dump is provided with the challenge.

## Concept

Your friend is building a simple website with a login page. To stop brute forcing and credential stuffing, they've added an IP-based rate limit. Can you bypass the rate limit, log in, and capture the flag? Setup Launch the challenge instance and open the login page. You'll need a wordlist of credentials - a credential dump is provided with the challenge.

## Objective

Reproduce the documented solution for Fool the Lockout picoCTF 2026 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

ffuf, burpsuite, sqlmap, python, strings, file, hydra

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the lockout mechanismObservationThe description calls out an IP-based rate limit, so find out exactly how many attempts it allows and how long its window runs before planning anything. Otherwise you hit lockouts mid-attack.The source code reveals the exact constants: 10 attempts per 30-second window. Use these known values directly to build a proactive script rather than reacting to error

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-5dbca2f82f`
- Path: `https://picoctfsolutions.com/picoctf-2026-fool-the-lockout`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-fool-the-lockout

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
