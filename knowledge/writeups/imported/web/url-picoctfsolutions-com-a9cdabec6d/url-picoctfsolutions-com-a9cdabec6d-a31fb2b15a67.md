# Crack the Gate 2 picoMini by CMU-Africa Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-23FE229507F0198C`
> Repository: url/picoctfsolutions-com-a9cdabec6d
> Original path: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-gate-2
> Source: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-gate-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** Picoctfsolutions Com A 9 Cdabec 6 D
**Difficulty:** 

## Description

The login page now rate-limits attempts per IP address. You must brute-force the password from a provided wordlist while rotating IP headers to bypass the lockout. Setup Download the provided wordlist. Launch Burp Suite or prepare a curl loop.

## Concept

The login page now rate-limits attempts per IP address. You must brute-force the password from a provided wordlist while rotating IP headers to bypass the lockout. Setup Download the provided wordlist. Launch Burp Suite or prepare a curl loop.

## Objective

Reproduce the documented solution for Crack the Gate 2 picoMini by CMU-Africa Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

ffuf, burpsuite, curl, netcat, strings, file, hydra

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the rate limitingObservationThe description mentions per-IP rate limiting that blocks after a handful of failures. Any brute-force tool from a single IP gets locked out almost immediately, so the bypass has to target how the server identifies an IP.The server blocks an IP after approximately 5 failed attempts. Standard tools like Hydra will be locked out quickly.Learn moreRate limiting is

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-a9cdabec6d`
- Path: `https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-gate-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-cmu-africa-crack-the-gate-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
