# Local Authority picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A5C194BB20D23205`
> Repository: url/picoctfsolutions-com-6c8babe8ab
> Original path: https://picoctfsolutions.com/picoctf-2022-local-authority
> Source: https://picoctfsolutions.com/picoctf-2022-local-authority
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** picoCTF
**Difficulty:** 

## Description

The Local Authority portal hides its credentials inside ancillary JavaScript. Browse the secondary login file to enumerate referenced assets and recover the cleartext username/password pair. Setup Web View the page source; it references a POST to login.php even though that file isn't linked anywhere. Manually browse to /login.php to load the script includes, then inspect secure.js for hard-coded credentials. Return to the original page and sign in with the recovered username/password to reach admin.php.

## Concept

The Local Authority portal hides its credentials inside ancillary JavaScript. Browse the secondary login file to enumerate referenced assets and recover the cleartext username/password pair. Setup Web View the page source; it references a POST to login.php even though that file isn't linked anywhere. Manually browse to /login.php to load the script includes, then inspect secure.js for hard-coded credentials. Return to the original page and sign in with the recovered username/password to reach admin.php.

## Objective

Reproduce the documented solution for Local Authority picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, burpsuite, wget, strings, file, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Enumerate hidden assetsObservationThe main page's form action points at login.php, though nothing links to that file. Navigate to it directly and its own script includes load, revealing further assets such as secure.js.Open login.php directly (e.g., http://saturn.picoctf.net:/login.php). The browser now lists secure.js among the sources.What didn't work firstTried: Right-clicking the main page and se

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-6c8babe8ab`
- Path: `https://picoctfsolutions.com/picoctf-2022-local-authority`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-local-authority

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
