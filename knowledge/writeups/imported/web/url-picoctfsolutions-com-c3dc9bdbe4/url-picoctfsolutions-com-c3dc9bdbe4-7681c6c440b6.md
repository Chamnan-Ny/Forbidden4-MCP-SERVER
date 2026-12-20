# Pachinko picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-418B935081F5C0DE`
> Repository: url/picoctfsolutions-com-c3dc9bdbe4
> Original path: https://picoctfsolutions.com/picoctf-2025-pachinko
> Source: https://picoctfsolutions.com/picoctf-2025-pachinko
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

The Pachinko exhibit hides two separate artifacts; this page covers flag one. Explore the website, submit circuits until the curators finally acknowledge you, and capture the flag that appears in the success toast. Setup Download server source Launch the instance to obtain your personalized website URL and port. Optionally pull the provided server.tar.gz to inspect the frontend code, although it is not required for flag one. Browse to the site and locate the "Submit Circuit" interaction. bash bash

## Concept

The Pachinko exhibit hides two separate artifacts; this page covers flag one. Explore the website, submit circuits until the curators finally acknowledge you, and capture the flag that appears in the success toast. Setup Download server source Launch the instance to obtain your personalized website URL and port. Optionally pull the provided server.tar.gz to inspect the frontend code, although it is not required for flag one. Browse to the site and locate the "Submit Circuit" interaction. bash bash

## Objective

Reproduce the documented solution for Pachinko picoCTF 2025 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, curl, wget, netcat, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Probabilistic-reward endpoints are a real (and weird) pattern in production web apps - the Web Challenges and Real-World Bug Patterns guide covers the DevTools workflow that catches the response no matter how fast the UI clears. 1. Step 1Submit circuits and watch the network panelObservationThe description says to submit circuits until the curators acknowledge you, so the flag sits behind a probabilistic serv

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-c3dc9bdbe4`
- Path: `https://picoctfsolutions.com/picoctf-2025-pachinko`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-pachinko

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
