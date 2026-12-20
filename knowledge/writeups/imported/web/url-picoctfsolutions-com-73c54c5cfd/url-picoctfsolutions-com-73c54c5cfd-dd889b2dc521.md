# logon picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-92393F8DD274E8EF`
> Repository: url/picoctfsolutions-com-73c54c5cfd
> Original path: https://picoctfsolutions.com/picoctf-2019-logon
> Source: https://picoctfsolutions.com/picoctf-2019-logon
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

The factory needs your help! Log in and access the flag at the provided website. Setup Web Open the challenge login page in your browser.

## Concept

The factory needs your help! Log in and access the flag at the provided website. Setup Web Open the challenge login page in your browser.

## Objective

Reproduce the documented solution for logon picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, sqlmap, curl, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Log in with any credentialsObservationThe description says to log in and access the flag, but hands over no credentials. So the server grants a session to anyone, and the real vulnerability is in what happens after login.The login form accepts any username and password - submit whatever you like. After logging in, the page will say you are not an admin.What didn't work firstTried: Trying common defau

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-73c54c5cfd`
- Path: `https://picoctfsolutions.com/picoctf-2019-logon`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-logon

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
