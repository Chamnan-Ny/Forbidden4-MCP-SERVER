# Bookmarklet picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-623CB456FBB4C86B`
> Repository: url/picoctfsolutions-com-48d2d77c4e
> Original path: https://picoctfsolutions.com/picoctf-2024-bookmarklet
> Source: https://picoctfsolutions.com/picoctf-2024-bookmarklet
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** picoCTF
**Difficulty:** 

## Description

Why search for the flag when I can make a bookmarklet to print it for me? Setup Browser only Browse to the challenge page and find the flag! Copy the bookmarklet code displayed on the page to inspect it.

## Concept

Why search for the flag when I can make a bookmarklet to print it for me? Setup Browser only Browse to the challenge page and find the flag! Copy the bookmarklet code displayed on the page to inspect it.

## Objective

Reproduce the documented solution for Bookmarklet picoCTF 2024 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

nmap, curl, netcat, strings, tshark, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The challenge page hosts an encrypted flag string and a bookmarklet snippet that decrypts it. The bookmarklet iterates through the encrypted bytes and subtracts a repeating key ( "picoctf" ) character-by-character (mod 256) to recover the flag, then pops the result via alert() . 1. Step 1Create a bookmarklet manuallyObservationThe page hands you a snippet beginning with javascript: and calls it a bookmarklet.

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-48d2d77c4e`
- Path: `https://picoctfsolutions.com/picoctf-2024-bookmarklet`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-bookmarklet

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
