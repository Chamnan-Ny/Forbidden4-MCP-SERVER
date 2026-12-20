# Java Script Kiddie picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-070BB22F520234E7`
> Repository: url/picoctfsolutions-com-934b4ff5e3
> Original path: https://picoctfsolutions.com/picoctf-2019-java-script-kiddie
> Source: https://picoctfsolutions.com/picoctf-2019-java-script-kiddie
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

The image is formed by combining two hex strings. Solve the key to reveal the image.

## Concept

The image is formed by combining two hex strings. Solve the key to reveal the image.

## Objective

Reproduce the documented solution for Java Script Kiddie picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1View the page sourceObservationThe challenge is called 'Java Script Kiddie' and takes a key on a web page. So the scrambling logic and the hardcoded byte data are both sitting in the client-side JavaScript.Open the challenge URL and view page source (Ctrl+U). Find the JavaScript that combines a user-supplied key with a hardcoded hex string to produce the bytes of a PNG image.Learn moreThe JavaScript

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-934b4ff5e3`
- Path: `https://picoctfsolutions.com/picoctf-2019-java-script-kiddie`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-java-script-kiddie

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
