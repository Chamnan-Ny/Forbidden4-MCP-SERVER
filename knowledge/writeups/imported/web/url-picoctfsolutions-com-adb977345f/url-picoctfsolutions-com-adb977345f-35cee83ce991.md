# notepad picoMini by redpwn Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-71F2749D5C2C7D51`
> Repository: url/picoctfsolutions-com-adb977345f
> Original path: https://picoctfsolutions.com/picomini-by-redpwn-notepad
> Source: https://picoctfsolutions.com/picomini-by-redpwn-notepad
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Picoctfsolutions Com Adb 977345 F
**Difficulty:** 

## Description

A note-taking app stores notes as files. Path traversal via backslash + SSTI leads to RCE. Setup Remote Open the challenge URL and try creating a note to understand how the app works.

## Concept

A note-taking app stores notes as files. Path traversal via backslash + SSTI leads to RCE. Setup Remote Open the challenge URL and try creating a note to understand how the app works.

## Objective

Reproduce the documented solution for notepad picoMini by redpwn Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

curl, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the filename behaviorObservationThe app uses note content directly as a filename under notes/ and filters only forward slashes. That sanitization is incomplete: a backslash may pass the filter and get normalized afterwards.When you create a note, the first 128 characters of your note content become the filename under a notes/ directory. The app filters forward slashes / but not backslashes

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-adb977345f`
- Path: `https://picoctfsolutions.com/picomini-by-redpwn-notepad`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-redpwn-notepad

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
