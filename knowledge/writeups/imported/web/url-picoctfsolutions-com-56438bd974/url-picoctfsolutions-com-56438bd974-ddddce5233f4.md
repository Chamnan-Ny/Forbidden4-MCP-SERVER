# Startup Company picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A11EDE1EC3E3784`
> Repository: url/picoctfsolutions-com-56438bd974
> Original path: https://picoctfsolutions.com/picoctf-2021-startup-company
> Source: https://picoctfsolutions.com/picoctf-2021-startup-company
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

A startup-funding web app where you make a contribution. The amount field is restricted to numbers in the browser, but the server drops it straight into a SQLite query unsanitized. Inject with SQLite's || string-concatenation operator to pull the flag out of the users table. Setup Remote (web) Open the site and find the contribution / donation amount field. Use browser dev tools or curl/Burp to send a value the client-side 'numbers only' restriction would normally block. bash

## Concept

A startup-funding web app where you make a contribution. The amount field is restricted to numbers in the browser, but the server drops it straight into a SQLite query unsanitized. Inject with SQLite's || string-concatenation operator to pull the flag out of the users table. Setup Remote (web) Open the site and find the contribution / donation amount field. Use browser dev tools or curl/Burp to send a value the client-side 'numbers only' restriction would normally block. bash

## Objective

Reproduce the documented solution for Startup Company picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, sqlmap, curl, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Get past the client-side number filterObservationThe contribution amount field is restricted to numbers by a browser-side attribute, which is cosmetic validation only. Send a non-numeric string with curl, or edit the DOM, and it never applies.The donation amount input is constrained to numbers by a client-side class/attribute. That is cosmetic: remove the restriction in dev tools (delete the class or

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-56438bd974`
- Path: `https://picoctfsolutions.com/picoctf-2021-startup-company`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-startup-company

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
