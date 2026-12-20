# Unminify picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F412A5F6CF8014E4`
> Repository: url/picoctfsolutions-com-6004759e3a
> Original path: https://picoctfsolutions.com/picoctf-2024-unminify
> Source: https://picoctfsolutions.com/picoctf-2024-unminify
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

I don't like scrolling down to read the code of my website, so I've squished it. As a bonus, my pages load faster! Browse here, and find the flag! Setup View-source Browse to the provided URL (http://titan.picoctf.net:/) and open DevTools.

## Concept

I don't like scrolling down to read the code of my website, so I've squished it. As a bonus, my pages load faster! Browse here, and find the flag! Setup View-source Browse to the provided URL (http://titan.picoctf.net:/) and open DevTools.

## Objective

Reproduce the documented solution for Unminify picoCTF 2024 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, curl, strings, file, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Inspect the DOMObservationThe page says the HTML is squished, meaning minified. The flag is still there in plaintext; search DevTools for the <REDACTED_FLAG>

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-6004759e3a`
- Path: `https://picoctfsolutions.com/picoctf-2024-unminify`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-unminify

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
