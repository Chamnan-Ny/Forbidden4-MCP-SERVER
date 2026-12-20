# Bithug picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8693A61C10EC9949`
> Repository: url/picoctfsolutions-com-6c9ab35f26
> Original path: https://picoctfsolutions.com/picoctf-2021-bithug
> Source: https://picoctfsolutions.com/picoctf-2021-bithug
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** picoCTF
**Difficulty:** 

## Description

A git hosting service. Log in and find the flag hidden in a private repository you have no direct access to. Setup Open the challenge URL and create an account. bash

## Concept

A git hosting service. Log in and find the flag hidden in a private repository you have no direct access to. Setup Open the challenge URL and create an account. bash

## Objective

Reproduce the documented solution for Bithug picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

curl, strings, file, tshark, tcpdump, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the authorization modelObservationThe description puts the flag in a private repository with no direct access. So the question is how the server decides who is authorized, and whether any privileged code path can be reached from outside.After registering and exploring the Bithug UI, check the source or experiment with the API. The server grants admin privileges to any HTTP request that arr

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-6c9ab35f26`
- Path: `https://picoctfsolutions.com/picoctf-2021-bithug`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-bithug

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
