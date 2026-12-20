# IntroToBurp picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08A529B78BDFEF5B`
> Repository: url/picoctfsolutions-com-676b0ea618
> Original path: https://picoctfsolutions.com/picoctf-2024-introtoburp
> Source: https://picoctfsolutions.com/picoctf-2024-introtoburp
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

Try here to find the flag Setup Burp proxy Launch Burp Suite Community Edition (or your preferred MITM proxy) and its embedded browser. Browse to the provided URL (http://titan.picoctf.net:/) through the proxy. bash

## Concept

Try here to find the flag Setup Burp proxy Launch Burp Suite Community Edition (or your preferred MITM proxy) and its embedded browser. Browse to the provided URL (http://titan.picoctf.net:/) through the proxy. bash

## Objective

Reproduce the documented solution for IntroToBurp picoCTF 2024 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, curl, python, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The Burp Suite for picoCTF guide walks the proxy setup, Repeater workflow, and keyboard shortcuts this challenge depends on. The Web Challenges and Real-World Bug Patterns guide catalogs the proxy-tampering bug class this OTP bypass falls under, with a chapter on client-side validation that doesn't exist on the server. 1. Step 1Register with dummy dataObservationThe landing page shows a registration form befo

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-676b0ea618`
- Path: `https://picoctfsolutions.com/picoctf-2024-introtoburp`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-introtoburp

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
