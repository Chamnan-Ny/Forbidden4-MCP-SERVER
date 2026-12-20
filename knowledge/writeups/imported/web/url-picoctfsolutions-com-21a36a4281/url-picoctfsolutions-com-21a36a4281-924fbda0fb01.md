# MatchTheRegex picoCTF 2023 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEE040B0A5145EF3`
> Repository: url/picoctfsolutions-com-21a36a4281
> Original path: https://picoctfsolutions.com/picoctf-2023-matchtheregex
> Source: https://picoctfsolutions.com/picoctf-2023-matchtheregex
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

A simple login form only checks whether your input matches a hidden regular expression. View-source reveals the required pattern. Setup Open the challenge site in your browser. Open DevTools (F12) or right-click and select View Page Source.

## Concept

A simple login form only checks whether your input matches a hidden regular expression. View-source reveals the required pattern. Setup Open the challenge site in your browser. Open DevTools (F12) or right-click and select View Page Source.

## Objective

Reproduce the documented solution for MatchTheRegex picoCTF 2023 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, curl, strings, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Derive the patternObservationThe challenge is a login form validating input against a hidden pattern. Any logic the browser executes is readable, so the regex itself is in the client-side source.Searching the page source reveals a comment with the regex ^p.....F!?, which matches a literal p, then exactly 5 of any character, then F, then an optional !. That's 7 to 8 characters total. picoCTF (7 chars)

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-21a36a4281`
- Path: `https://picoctfsolutions.com/picoctf-2023-matchtheregex`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-matchtheregex

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
