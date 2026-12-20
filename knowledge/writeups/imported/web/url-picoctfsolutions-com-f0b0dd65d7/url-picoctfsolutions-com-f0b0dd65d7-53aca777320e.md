# JAuth picoGym Exclusive Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ECBB81B8DE74C024`
> Repository: url/picoctfsolutions-com-f0b0dd65d7
> Original path: https://picoctfsolutions.com/picogym-exclusive-jauth
> Source: https://picoctfsolutions.com/picogym-exclusive-jauth
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Picoctfsolutions Com F 0 B 0 Dd 65 D 7
**Difficulty:** 

## Description

JAuth stores session state in a JWT cookie. Because the token accepts alg=none, you can rewrite the payload to grant yourself admin access and bypass authentication. Setup JWT tampering Visit http://saturn.picoctf.net:/ and log in with the provided test/Test123! credentials. Open DevTools → Application → Cookies to copy the issued JWT. It contains three base64url segments separated by dots.

## Concept

JAuth stores session state in a JWT cookie. Because the token accepts alg=none, you can rewrite the payload to grant yourself admin access and bypass authentication. Setup JWT tampering Visit http://saturn.picoctf.net:/ and log in with the provided test/Test123! credentials. Open DevTools → Application → Cookies to copy the issued JWT. It contains three base64url segments separated by dots.

## Objective

Reproduce the documented solution for JAuth picoGym Exclusive Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, strings, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Decode the tokenObservationThe session cookie is a long opaque string in three dot-separated segments, which is a JWT. Decode the header and payload and see which claims control authorization.Base64-decode the first two segments. The header uses HS256 and the payload contains role:"user". Leave the signature segment blank for now.Learn moreA JSON Web Token (JWT) is a compact, URL-safe token format us

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-f0b0dd65d7`
- Path: `https://picoctfsolutions.com/picogym-exclusive-jauth`
- Commit: ``
- URL: https://picoctfsolutions.com/picogym-exclusive-jauth

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
