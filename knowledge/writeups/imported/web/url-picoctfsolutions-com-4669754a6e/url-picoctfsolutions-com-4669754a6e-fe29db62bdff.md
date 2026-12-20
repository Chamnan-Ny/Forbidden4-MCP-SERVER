# cancri-sp picoCTF 2023 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D207EC0147FB7A2C`
> Repository: url/picoctfsolutions-com-4669754a6e
> Original path: https://picoctfsolutions.com/picoctf-2023-cancri-sp
> Source: https://picoctfsolutions.com/picoctf-2023-cancri-sp
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

A 500-point web challenge that went unsolved during picoCTF 2023, with no public solution since. The live instance ships an unusually large source archive (around 1 GB), which points at a multi-service / multi-tier application rather than a single small app. The page below is an honest, clearly-labeled methodology for the most likely vulnerability class (an SSRF-to-internal-service chain), not a verified step-by-step solve. Setup Pull the live instance's source.tar.gz (it is large, around 1 GB; budget disk and bandwidth) and map the services it bundles before touching the app. Open the challenge URL and use Burp Suite to intercept and replay requests. bash bash

## Concept

A 500-point web challenge that went unsolved during picoCTF 2023, with no public solution since. The live instance ships an unusually large source archive (around 1 GB), which points at a multi-service / multi-tier application rather than a single small app. The page below is an honest, clearly-labeled methodology for the most likely vulnerability class (an SSRF-to-internal-service chain), not a verified step-by-step solve. Setup Pull the live instance's source.tar.gz (it is large, around 1 GB; budget disk and bandwidth) and map the services it bundles before touching the app. Open the challenge URL and use Burp Suite to intercept and replay requests. bash bash

## Objective

Reproduce the documented solution for cancri-sp picoCTF 2023 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, curl, strings, file, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Status: unsolved, no public solution. This challenge was not solved during the competition, so the steps below are inferred from the challenge name and the large multi-service source bundle, not confirmed against a working solve. Treat the concrete endpoints and payloads as illustrative placeholders. The most defensible single guess for the bug class is an SSRF pivot into an internal service (with a SAML/SSO

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-4669754a6e`
- Path: `https://picoctfsolutions.com/picoctf-2023-cancri-sp`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-cancri-sp

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
