# elements picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E850E44E481C584`
> Repository: url/picoctfsolutions-com-1853cad756
> Original path: https://picoctfsolutions.com/picoctf-2024-elements
> Source: https://picoctfsolutions.com/picoctf-2024-elements
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

A crafting game in the style of Little Alchemy: combine base elements to discover new ones. The twist is that the recipe you submit is rendered into an admin bot's page, so the real goal is to craft an 'XSS' element, fire it inside a strict Content Security Policy, and exfiltrate the flag. This was the second-least-solved challenge of picoCTF 2024. Setup Remote (web) Open the challenge site and read how /craft and /remoteCraft work. Inspect the response headers to read the Content-Security-Policy the admin page enforces. Stand up an external collector (ngrok, webhook.site) to receive the exfiltrated flag.

## Concept

A crafting game in the style of Little Alchemy: combine base elements to discover new ones. The twist is that the recipe you submit is rendered into an admin bot's page, so the real goal is to craft an 'XSS' element, fire it inside a strict Content Security Policy, and exfiltrate the flag. This was the second-least-solved challenge of picoCTF 2024. Setup Remote (web) Open the challenge site and read how /craft and /remoteCraft work. Inspect the response headers to read the Content-Security-Policy the admin page enforces. Stand up an external collector (ngrok, webhook.site) to receive the exfiltrated flag.

## Objective

Reproduce the documented solution for elements picoCTF 2024 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Model the crafting graph and reach the XSS elementObservationThe game only lets you craft an element when both ingredients are already unlocked, so the XSS element's whole dependency tree has to be built in order. Treat the recipe list as a directed acyclic graph and topologically sort it.The game defines recipes like 'Exploit + Web Design = XSS'. To unlock the XSS element you must craft every ingred

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-1853cad756`
- Path: `https://picoctfsolutions.com/picoctf-2024-elements`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-elements

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
