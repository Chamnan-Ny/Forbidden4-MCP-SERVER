# Search source picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F2836DA411BD883`
> Repository: url/picoctfsolutions-com-922cd8c5b2
> Original path: https://picoctfsolutions.com/picoctf-2022-search-source
> Source: https://picoctfsolutions.com/picoctf-2022-search-source
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

A sprawling static site hides the flag somewhere in its source tree. Mirror the entire site and grep for picoCTF. Setup Web Use wget -r -np -k to recursively download the entire site without traversing upward. Run grep -R picoCTF inside the mirrored directory to locate the flag. bash bash bash

## Concept

A sprawling static site hides the flag somewhere in its source tree. Mirror the entire site and grep for picoCTF. Setup Web Use wget -r -np -k to recursively download the entire site without traversing upward. Run grep -R picoCTF inside the mirrored directory to locate the flag. bash bash bash

## Objective

Reproduce the documented solution for Search source picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, wget, strings, file, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Mirror everythingObservationThe challenge is a sprawling static site with no obvious place for the flag. Mirroring the whole thing with wget and searching locally beats clicking through page by page.wget -r -np -k recursively pulls down every linked file (-r), refuses to climb above the starting directory (-np = no-parent), and rewrites links inside the local copy so the mirror is browsable offline (

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-922cd8c5b2`
- Path: `https://picoctfsolutions.com/picoctf-2022-search-source`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-search-source

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
