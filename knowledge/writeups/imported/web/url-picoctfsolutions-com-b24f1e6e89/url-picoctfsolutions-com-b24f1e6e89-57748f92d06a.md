# where are the robots picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B7AC5A479A760142`
> Repository: url/picoctfsolutions-com-b24f1e6e89
> Original path: https://picoctfsolutions.com/picoctf-2019-where-are-the-robots
> Source: https://picoctfsolutions.com/picoctf-2019-where-are-the-robots
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you find the robots? A website URL is provided - figure out where they are hiding. Setup Web Open the provided challenge website URL in your browser.

## Concept

Can you find the robots? A website URL is provided - figure out where they are hiding. Setup Web Open the provided challenge website URL in your browser.

## Objective

Reproduce the documented solution for where are the robots picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gobuster, ffuf, feroxbuster, burpsuite, curl, netcat, strings, file, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Check robots.txtObservationThe challenge is called 'Where Are the Robots', a direct nod to robots.txt, which every web server exposes publicly at its root. Reading that file should reveal the hidden path.robots.txt is a public file at the root of every website that instructs search engine crawlers which paths not to index. It ironically reveals 'secret' paths to any human visitor. Navigate to /robots

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-b24f1e6e89`
- Path: `https://picoctfsolutions.com/picoctf-2019-where-are-the-robots`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-where-are-the-robots

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
