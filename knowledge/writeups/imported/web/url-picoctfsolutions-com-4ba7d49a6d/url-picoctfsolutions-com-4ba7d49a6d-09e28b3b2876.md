# paper-2 picoCTF 2026 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E6D96A788BB14235`
> Repository: url/picoctfsolutions-com-4ba7d49a6d
> Original path: https://picoctfsolutions.com/picoctf-2026-paper-2
> Source: https://picoctfsolutions.com/picoctf-2026-paper-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

A piece of paper is a blank canvas, what do you want on yours? Source code: paper-2.tar. Setup Download paper-2.tar Download and extract paper-2.tar. Read the source code to understand the app's architecture: XSLT upload, Redis caching, bot visit flow, and CSP headers. bash bash bash

## Concept

A piece of paper is a blank canvas, what do you want on yours? Source code: paper-2.tar. Setup Download paper-2.tar Download and extract paper-2.tar. Read the source code to understand the app's architecture: XSLT upload, Redis caching, bot visit flow, and CSP headers. bash bash bash

## Objective

Reproduce the documented solution for paper-2 picoCTF 2026 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

sqlmap, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the attack surfaceObservationThe app combines XSLT upload, a bot visitor carrying an auth cookie, and a CSP of script-src none with default-src self. No JavaScript, no cross-origin exfiltration. That leaves a same-origin read paired with an out-of-band leak channel.The app stores a bot's secret cookie in Redis with a 60-second TTL and allows XSLT stylesheets to be uploaded. CSP is set to s

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-4ba7d49a6d`
- Path: `https://picoctfsolutions.com/picoctf-2026-paper-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-paper-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
