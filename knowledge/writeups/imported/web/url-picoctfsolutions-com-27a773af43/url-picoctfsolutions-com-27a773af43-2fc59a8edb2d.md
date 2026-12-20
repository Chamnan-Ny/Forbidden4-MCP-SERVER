# Includes picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E60A4332B85C69C9`
> Repository: url/picoctfsolutions-com-27a773af43
> Original path: https://picoctfsolutions.com/picoctf-2022-includes
> Source: https://picoctfsolutions.com/picoctf-2022-includes
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

Another static page hides information across the files it includes. Inspect each asset referenced in DevTools to stitch together the full flag. Setup Visit challenge Open the site in your browser and launch the developer tools (F12). Look under the Sources tab to view index.html, script.js, and style.css. Each static file reveals part of the flag; concatenate them in order.

## Concept

Another static page hides information across the files it includes. Inspect each asset referenced in DevTools to stitch together the full flag. Setup Visit challenge Open the site in your browser and launch the developer tools (F12). Look under the Sources tab to view index.html, script.js, and style.css. Each static file reveals part of the flag; concatenate them in order.

## Objective

Reproduce the documented solution for Includes picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, curl, wget, strings, file, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Collect the CSS portionObservationThe description talks about the files a page includes, and the setup names style.css as one of them. A CSS comment is invisible on screen while sitting fully intact in the source, which makes the stylesheet the place to look.style.css contains the first half of the flag inside a /* ... */ comment. Pull it programmatically with grep -o '<REDACTED_FLAG>' style.css so you

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-27a773af43`
- Path: `https://picoctfsolutions.com/picoctf-2022-includes`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-includes

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
