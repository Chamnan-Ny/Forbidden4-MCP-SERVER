# Secrets picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-03E990FB3E2FE44B`
> Repository: url/picoctfsolutions-com-e66a21cb47
> Original path: https://picoctfsolutions.com/picoctf-2022-secrets
> Source: https://picoctfsolutions.com/picoctf-2022-secrets
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** picoCTF
**Difficulty:** 

## Description

Multiple nested directories hide the real flag page. Mirror the site or manually enumerate /secret/hidden/superhidden/ until you discover the correct HTML. Setup Web Recursively download the site ( wget -m http://saturn.picoctf.net:/ ) or probe the directories manually. Follow the hints ( /secret , /secret/hidden , /secret/hidden/superhidden ) until you land on the flag page. bash bash bash

## Concept

Multiple nested directories hide the real flag page. Mirror the site or manually enumerate /secret/hidden/superhidden/ until you discover the correct HTML. Setup Web Recursively download the site ( wget -m http://saturn.picoctf.net:/ ) or probe the directories manually. Follow the hints ( /secret , /secret/hidden , /secret/hidden/superhidden ) until you land on the flag page. bash bash bash

## Objective

Reproduce the documented solution for Secrets picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, nikto, curl, wget, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Mirror or crawlObservationThe description names a chain of nested directories, each deeper than anything the homepage links to. Recursively mirroring or crawling the site is the reliable way to find every layer.Using wget -m pulls down every referenced directory so you can explore offline. Alternatively, use curl to fetch each nested folder live.What didn't work firstTried: Clicking through the visib

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-e66a21cb47`
- Path: `https://picoctfsolutions.com/picoctf-2022-secrets`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-secrets

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
