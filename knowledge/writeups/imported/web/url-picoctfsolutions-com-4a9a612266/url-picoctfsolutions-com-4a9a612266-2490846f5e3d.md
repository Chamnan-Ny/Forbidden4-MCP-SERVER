# Trickster picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A9C5FCD9012F00E`
> Repository: url/picoctfsolutions-com-4a9a612266
> Original path: https://picoctfsolutions.com/picoctf-2024-trickster
> Source: https://picoctfsolutions.com/picoctf-2024-trickster
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** picoCTF
**Difficulty:** 

## Description

I found a web app that can help process images: PNG images only! Setup Web shell upload Connect to the instance to access the PNG processing app link.

## Concept

I found a web app that can help process images: PNG images only! Setup Web shell upload Connect to the instance to access the PNG processing app link.

## Objective

Reproduce the documented solution for Trickster picoCTF 2024 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

strings, file, binwalk, foremost, cyberchef

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the vulnerabilityObservationThe app says it accepts only PNG images, so some validation is happening. If both the magic-byte check and the filename check have gaps, a single file can slip through both.See the file upload exploitation and web challenge bug patterns posts for the broader pattern. The validator does two checks:PNG magic bytes (89 50 4E 47 0D 0A 1A 0A) at the start of the file

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-4a9a612266`
- Path: `https://picoctfsolutions.com/picoctf-2024-trickster`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-trickster

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
