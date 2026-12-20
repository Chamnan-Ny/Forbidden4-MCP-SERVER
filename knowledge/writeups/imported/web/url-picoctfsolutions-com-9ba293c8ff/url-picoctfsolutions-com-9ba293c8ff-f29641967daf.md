# Insp3ct0r picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED24DC74DE195D7F`
> Repository: url/picoctfsolutions-com-9ba293c8ff
> Original path: https://picoctfsolutions.com/picoctf-2019-insp3ct0r
> Source: https://picoctfsolutions.com/picoctf-2019-insp3ct0r
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

Kishor Balan tipped us off about a website with something hidden inside. The flag is split across the HTML, CSS, and JavaScript. Setup Web Open the provided challenge URL in your browser.

## Concept

Kishor Balan tipped us off about a website with something hidden inside. The flag is split across the HTML, CSS, and JavaScript. Setup Web Open the provided challenge URL in your browser.

## Objective

Reproduce the documented solution for Insp3ct0r picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, wget, strings, file, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Check the HTML source for part 1ObservationThe description says the flag is hidden inside the website, and the name Insp3ct0r points at the browser inspector. The raw HTML source, and any comments in it, is the first place to look.Right-click the page and select View Page Source (or press Ctrl+U). Scroll through the HTML and look for a comment containing part 1 of the flag.What didn't work firstTried

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-9ba293c8ff`
- Path: `https://picoctfsolutions.com/picoctf-2019-insp3ct0r`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-insp3ct0r

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
