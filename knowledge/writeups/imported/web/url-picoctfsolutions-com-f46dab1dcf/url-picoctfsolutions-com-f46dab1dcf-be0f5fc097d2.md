# Live Art picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB67F0EA5BED1E46`
> Repository: url/picoctfsolutions-com-f46dab1dcf
> Original path: https://picoctfsolutions.com/picoctf-2022-live-art
> Source: https://picoctfsolutions.com/picoctf-2022-live-art
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

A collaborative pixel-art web app with an admin bot. This was one of the hardest web challenges of picoCTF 2022 (500 points) and went largely unsolved. No verified public solution is available, so the page below is an honest, clearly-labeled methodology for auditing this kind of admin-bot web app, not a confirmed step-by-step solve. Treat the endpoints and payloads as illustrative until verified against the real source. Setup Interact with the pixel-art app to understand the drawing mechanics. Analyze the source code for CSRF protections, XSS sinks, or race conditions. Set up an exfiltration listener and craft a malicious payload. bash bash bash

## Concept

A collaborative pixel-art web app with an admin bot. This was one of the hardest web challenges of picoCTF 2022 (500 points) and went largely unsolved. No verified public solution is available, so the page below is an honest, clearly-labeled methodology for auditing this kind of admin-bot web app, not a confirmed step-by-step solve. Treat the endpoints and payloads as illustrative until verified against the real source. Setup Interact with the pixel-art app to understand the drawing mechanics. Analyze the source code for CSRF protections, XSS sinks, or race conditions. Set up an exfiltration listener and craft a malicious payload. bash bash bash

## Objective

Reproduce the documented solution for Live Art picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, curl, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Audit the app for vulnerabilitiesObservationThe challenge is a collaborative pixel-art app with an admin bot that visits URLs. The attack surface is that bot's authenticated session, which narrows the audit to CSRF, stored XSS, and race conditions.Read the page source and JavaScript. Look for: missing CSRF tokens on state-changing requests, unsanitized innerHTML rendering of art titles or description

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-f46dab1dcf`
- Path: `https://picoctfsolutions.com/picoctf-2022-live-art`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-live-art

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
