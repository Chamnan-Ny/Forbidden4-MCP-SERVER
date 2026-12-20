# Crack the Gate 1 picoMini by CMU-Africa Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDE361ED6D77AEB1`
> Repository: url/picoctfsolutions-com-7a1418b45e
> Original path: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-gate-1
> Source: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-gate-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Picoctfsolutions Com 7 A 1418 B 45 E
**Difficulty:** 

## Description

A login portal guards access to ctf-player@picoctf.org. The developer left something helpful in the HTML source - can you spot it? Setup Open the login page and view the HTML source.

## Concept

A login portal guards access to ctf-player@picoctf.org. The developer left something helpful in the HTML source - can you spot it? Setup Open the login page and view the HTML source.

## Objective

Reproduce the documented solution for Crack the Gate 1 picoMini by CMU-Africa Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, sqlmap, curl, python, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Find and decode the hidden commentObservationThe HTML source holds a comment full of garbled text that still keeps its word boundaries and letter frequency. Those are ROT13 hallmarks, so decoding it should reveal a developer note.View the page source and locate the ROT13-encoded HTML comment. Decode it with tr or an online ROT13 tool. The comment reveals a custom HTTP header that bypasses authenticat

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-7a1418b45e`
- Path: `https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-gate-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-gate-1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
