# X marks the spot picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-94619146C4ABB4B1`
> Repository: url/picoctfsolutions-com-c319a9cc64
> Original path: https://picoctfsolutions.com/picoctf-2021-x-marks-the-spot
> Source: https://picoctfsolutions.com/picoctf-2021-x-marks-the-spot
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

There is a login page. Can you bypass it? The hint says XPath. Setup Remote Navigate to the challenge login page. bash

## Concept

There is a login page. Can you bypass it? The hint says XPath. Setup Remote Navigate to the challenge login page. bash

## Objective

Reproduce the documented solution for X marks the spot picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

sqlmap, curl, python, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Test for XPath injectionObservationThe hint names XPath outright, and the login page takes free-form text. So the backend is embedding user strings straight into an XPath expression, which a mismatched quote will break.Try injecting a single quote in the username field. If the page returns a different error than a normal login failure, the backend is using XPath to look up credentials. A payload like

**Expected:** reveals hints one step at a time.

**Fallback:** If the page returns a different error than a normal login failure, the backend is using XPath to look up credentials.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-c319a9cc64`
- Path: `https://picoctfsolutions.com/picoctf-2021-x-marks-the-spot`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-x-marks-the-spot

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
