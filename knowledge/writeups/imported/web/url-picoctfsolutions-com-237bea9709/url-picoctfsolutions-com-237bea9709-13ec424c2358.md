# Roboto Sans picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1EE6A4962F4EE27`
> Repository: url/picoctfsolutions-com-237bea9709
> Original path: https://picoctfsolutions.com/picoctf-2022-roboto-sans
> Source: https://picoctfsolutions.com/picoctf-2022-roboto-sans
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** picoCTF
**Difficulty:** 

## Description

Inspect the site's /robots.txt. The developer left Base64-encoded hints pointing to the real flag file. Setup Web Open the site in your browser and have curl/CyberChef ready for inspecting and decoding the response. bash

## Concept

Inspect the site's /robots.txt. The developer left Base64-encoded hints pointing to the real flag file. Setup Web Open the site in your browser and have curl/CyberChef ready for inspecting and decoding the response. bash

## Objective

Reproduce the documented solution for Roboto Sans picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, curl, strings, file, cyberchef, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Read robots.txtObservationThe name puns on robots.txt, and the description says the developer left hints there. Read /robots.txt for hidden or disallowed paths.robots.txt is a plain-text directive file with three main fields: User-agent (which crawlers a rule applies to), Allow, and Disallow (paths to skip). This site lists encoded strings alongside the disallow rules. Decoding them reveals exact fil

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-237bea9709`
- Path: `https://picoctfsolutions.com/picoctf-2022-roboto-sans`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-roboto-sans

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
