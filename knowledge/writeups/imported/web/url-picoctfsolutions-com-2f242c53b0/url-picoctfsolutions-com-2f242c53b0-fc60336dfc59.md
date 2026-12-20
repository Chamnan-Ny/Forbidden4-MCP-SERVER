# Hashgate picoCTF 2026 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E46919E84DB1473`
> Repository: url/picoctfsolutions-com-2f242c53b0
> Original path: https://picoctfsolutions.com/picoctf-2026-hashgate
> Source: https://picoctfsolutions.com/picoctf-2026-hashgate
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** picoCTF
**Difficulty:** 

## Description

You have gotten access to an organisation's portal. Submit your email and password, and it redirects you to your profile. But be careful: just because access to the admin isn't directly exposed doesn't mean it's secure. Can you find your way into the admin's profile and capture the flag? Setup Launch the challenge instance and open the web portal. View the page source of the login page to find the embedded credentials (guest@picoctf.org / guest), then log in with those to access your profile.

## Concept

You have gotten access to an organisation's portal. Submit your email and password, and it redirects you to your profile. But be careful: just because access to the admin isn't directly exposed doesn't mean it's secure. Can you find your way into the admin's profile and capture the flag? Setup Launch the challenge instance and open the web portal. View the page source of the login page to find the embedded credentials (guest@picoctf.org / guest), then log in with those to access your profile.

## Objective

Reproduce the documented solution for Hashgate picoCTF 2026 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, curl, netcat, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Observe the profile URL structureObservationThe profile URL carries a 32-hex-character segment, exactly an MD5 digest. The server is routing by hashing some per-user value rather than using a random identifier.After logging in, look at your profile URL. The 32-hex-character path segment is the shape of an MD5 hash, and a quick verify of MD5(your_user_id) confirms it: user ID 3000 maps to e93028bdc1aa

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-2f242c53b0`
- Path: `https://picoctfsolutions.com/picoctf-2026-hashgate`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-hashgate

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
