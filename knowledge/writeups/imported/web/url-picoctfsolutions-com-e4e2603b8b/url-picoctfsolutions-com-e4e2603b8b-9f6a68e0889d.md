# Inspect HTML picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E86D7900402089C4`
> Repository: url/picoctfsolutions-com-e4e2603b8b
> Original path: https://picoctfsolutions.com/picoctf-2022-inspect-html
> Source: https://picoctfsolutions.com/picoctf-2022-inspect-html
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `authentication_bypass`
**Platform:** picoCTF
**Difficulty:** 

## Description

An apparently empty blog hides its flag in the HTML comments. All you need to do is look under the hood. Setup Open site Load the supplied URL. Right-click anywhere on the page and choose "View Page Source" (or use your browser's developer tools). Scroll through the markup; the flag is embedded inside an HTML comment.

## Concept

An apparently empty blog hides its flag in the HTML comments. All you need to do is look under the hood. Setup Open site Load the supplied URL. Right-click anywhere on the page and choose "View Page Source" (or use your browser's developer tools). Scroll through the markup; the flag is embedded inside an HTML comment.

## Objective

Reproduce the documented solution for Inspect HTML picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, curl, strings, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Inspect the markupObservationThe page renders completely blank with no visible content. So the flag is not on screen at all, and an HTML comment in the raw source is the obvious place for it.Open View Page Source (Ctrl+U / Cmd+Option+U) and look for the block. To skip the eyeball step, grab the comment programmatically against the instance URL (the original jupiter.challenges.picoctf.org host is reti

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-e4e2603b8b`
- Path: `https://picoctfsolutions.com/picoctf-2022-inspect-html`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-inspect-html

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
