# Forbidden Paths picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FBAC6260BDF2711`
> Repository: url/picoctfsolutions-com-2f0f6fbf04
> Original path: https://picoctfsolutions.com/picoctf-2022-forbidden-paths
> Source: https://picoctfsolutions.com/picoctf-2022-forbidden-paths
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** picoCTF
**Difficulty:** 

## Description

The site blocks absolute paths but still reads files relative to the web root. Use directory traversal (../../../../flag.txt) to bypass the filter. Setup Web Submit filenames through the form. Absolute paths like /flag.txt are rejected, so supply a relative traversal path: ../../../../flag.txt .

## Concept

The site blocks absolute paths but still reads files relative to the web root. Use directory traversal (../../../../flag.txt) to bypass the filter. Setup Web Submit filenames through the form. Absolute paths like /flag.txt are rejected, so supply a relative traversal path: ../../../../flag.txt .

## Objective

Reproduce the documented solution for Forbidden Paths picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, nikto, burpsuite, python, strings, file, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the constraintObservationThe description says the site blocks absolute paths while still reading files relative to the web root. That is a naive leading-slash check, and a relative traversal walks past it once you count how many levels deep the webroot sits.The prompt reveals the webroot (/usr/share/nginx/html) and that the actual flag is /flag.txt. Count the slashes in the webroot to know

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-2f0f6fbf04`
- Path: `https://picoctfsolutions.com/picoctf-2022-forbidden-paths`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-forbidden-paths

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
