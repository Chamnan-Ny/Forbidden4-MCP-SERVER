# login picoMini by redpwn Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DACCC1CA2ED83F7A`
> Repository: url/picoctfsolutions-com-86d8065876
> Original path: https://picoctfsolutions.com/picomini-by-redpwn-login
> Source: https://picoctfsolutions.com/picomini-by-redpwn-login
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Picoctfsolutions Com 86 D 8065876
**Difficulty:** 

## Description

My dog-sitter's brother made this website but I can't log in; can you help? Setup Remote Open the challenge URL in your browser. Open the browser developer tools (F12) and navigate to the Sources or Debugger tab.

## Concept

My dog-sitter's brother made this website but I can't log in; can you help? Setup Remote Open the challenge URL in your browser. Open the browser developer tools (F12) and navigate to the Sources or Debugger tab.

## Objective

Reproduce the documented solution for login picoMini by redpwn Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

python, strings, hashcat, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. There is no database here and no SQL injection. The entire login check runs in client-side JavaScript, and the password it compares against is just base64. For the encoding background, see Base64, Hex, and Common CTF Encodings . 1. Step 1Read the page sourceObservationThe form submits with no network request to any backend, so the whole authentication runs client-side in JavaScript, where the page source will

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-86d8065876`
- Path: `https://picoctfsolutions.com/picomini-by-redpwn-login`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-redpwn-login

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
