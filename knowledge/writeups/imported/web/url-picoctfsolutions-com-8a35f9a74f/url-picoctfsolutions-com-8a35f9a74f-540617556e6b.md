# msfroggenerator2 picoCTF 2023 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9539E0D154D519B2`
> Repository: url/picoctfsolutions-com-8a35f9a74f
> Original path: https://picoctfsolutions.com/picoctf-2023-msfroggenerator2
> Source: https://picoctfsolutions.com/picoctf-2023-msfroggenerator2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

A frog image generator with a bot that visits submitted report URLs. The Traefik reverse proxy version used by the app converts semicolons to ampersands in query strings, letting you replace the URL parameter with a JavaScript payload that steals the flag from the bot's localStorage. Setup Read the provided source code to understand the four-container architecture: API, bot, Traefik, and OpenResty. bash

## Concept

A frog image generator with a bot that visits submitted report URLs. The Traefik reverse proxy version used by the app converts semicolons to ampersands in query strings, letting you replace the URL parameter with a JavaScript payload that steals the flag from the bot's localStorage. Setup Read the provided source code to understand the four-container architecture: API, bot, Traefik, and OpenResty. bash

## Objective

Reproduce the documented solution for msfroggenerator2 picoCTF 2023 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

curl, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the Traefik semicolon-to-ampersand quirkObservationThe source names Traefik as the reverse proxy, and the app takes a user-controlled url parameter for the bot. Traefik's odd semicolon handling in the query string is the way to inject a second url parameter that overrides the first.Traefik versions above 2.7.2 changed how they handle semicolons in query strings: a semicolon is treated as a

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-8a35f9a74f`
- Path: `https://picoctfsolutions.com/picoctf-2023-msfroggenerator2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-msfroggenerator2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
