# dont-use-client-side picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE59F092E53745B0`
> Repository: url/picoctfsolutions-com-8afaccd2f1
> Original path: https://picoctfsolutions.com/picoctf-2019-dont-use-client-side
> Source: https://picoctfsolutions.com/picoctf-2019-dont-use-client-side
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you find the flag? It is hidden in the HTML source of this page.

## Concept

Can you find the flag? It is hidden in the HTML source of this page.

## Objective

Reproduce the documented solution for dont-use-client-side picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, strings, file, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1View the page sourceObservationThe description says the flag is hidden in the page's HTML source. That means the password check runs in the browser rather than on a server, so the raw source is the place to look.Open the challenge URL. Press Ctrl+U (or right-click > View Page Source) to see the raw HTML. Look for a script tag containing the password validation logic.What didn't work firstTried: Openi

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1View the page sourceObservationThe description says to check the HTML source. So the password validation, correct password included, sits in a client-side script tag you can read straight from the raw page source.Open the challenge URL and view source (Ctrl+U). Find the JavaScript that validates the password. The logic will be obfuscated - variables may have random names and strings may be split into

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-8afaccd2f1`
- Path: `https://picoctfsolutions.com/picoctf-2019-dont-use-client-side`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-dont-use-client-side
- Source: https://picoctfsolutions.com/picoctf-2019-client-side-again

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
