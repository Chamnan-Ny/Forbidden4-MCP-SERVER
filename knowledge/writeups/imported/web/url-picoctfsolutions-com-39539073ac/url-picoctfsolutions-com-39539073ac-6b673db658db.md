# picobrowser picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE13556700DEBBB8`
> Repository: url/picoctfsolutions-com-39539073ac
> Original path: https://picoctfsolutions.com/picoctf-2019-picobrowser
> Source: https://picoctfsolutions.com/picoctf-2019-picobrowser
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

This website can be found at the challenge URL. But you can only view it with the picobrowser.

## Concept

This website can be found at the challenge URL. But you can only view it with the picobrowser.

## Objective

Reproduce the documented solution for picobrowser picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

curl, strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the User-Agent checkObservationThe description says the site can only be viewed with 'picobrowser'. That is a check on how the client identifies itself in an HTTP header, not real authentication.Visit the challenge URL in a normal browser. You will see a message saying the page can only be accessed with 'picobrowser'. The server checks the User-Agent HTTP header to determine what browser y

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-39539073ac`
- Path: `https://picoctfsolutions.com/picoctf-2019-picobrowser`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-picobrowser

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
