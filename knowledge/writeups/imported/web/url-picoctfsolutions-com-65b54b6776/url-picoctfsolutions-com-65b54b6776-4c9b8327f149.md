# findme picoCTF 2023 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6861279A273928F1`
> Repository: url/picoctfsolutions-com-65b54b6776
> Original path: https://picoctfsolutions.com/picoctf-2023-findme
> Source: https://picoctfsolutions.com/picoctf-2023-findme
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

After a login POST, the server issues two sequential 302 redirects whose Location headers carry Base64-encoded flag fragments. Capture the intermediate redirects in the browser DevTools Network tab to recover them. Setup Open the website, enter username test and password test!, and keep the Network tab open with "Preserve logs" enabled. Copy the id parameters returned in the response; they are Base64 fragments of the flag. bash bash

## Concept

After a login POST, the server issues two sequential 302 redirects whose Location headers carry Base64-encoded flag fragments. Capture the intermediate redirects in the browser DevTools Network tab to recover them. Setup Open the website, enter username test and password test!, and keep the Network tab open with "Preserve logs" enabled. Copy the id parameters returned in the response; they are Base64 fragments of the flag. bash bash

## Objective

Reproduce the documented solution for findme picoCTF 2023 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, curl, python, strings, cyberchef, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Login flows that leak data through redirect URLs are one of the patterns covered in Web challenges and real-world bug patterns . Recognizing Base64 by its alphabet and padding is in CTF encodings cheat sheet . 1. Step 1Capture the responseObservationThe login form fires a POST followed by 302 redirects, so the server is putting data in the Location header before the final page loads. Only the Network tab with

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-65b54b6776`
- Path: `https://picoctfsolutions.com/picoctf-2023-findme`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-findme

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
