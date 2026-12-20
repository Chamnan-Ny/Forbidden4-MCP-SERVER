# WebDecode picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4184D34E65F095B8`
> Repository: url/picoctfsolutions-com-e0f2e6d20e
> Original path: https://picoctfsolutions.com/picoctf-2024-webdecode
> Source: https://picoctfsolutions.com/picoctf-2024-webdecode
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Do you know how to use the web inspector? Start searching here to find the flag Setup Browser only Open the challenge URL in your browser and enable DevTools (Ctrl+Shift+I). Navigate to the About section where the hint lives.

## Concept

Do you know how to use the web inspector? Start searching here to find the flag Setup Browser only Open the challenge URL in your browser and enable DevTools (Ctrl+Shift+I). Navigate to the About section where the hint lives.

## Objective

Reproduce the documented solution for WebDecode picoCTF 2024 Solution and recover the flag.

## Prerequisites

- Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

gobuster, ffuf, burpsuite, strings, cyberchef, git, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Inspect the elementObservationThe prompt tells you to use the web inspector, so the flag is not on the rendered page. It is somewhere in the raw DOM, likely a non-standard attribute.The challenge prompt says use the web inspector. Open DevTools (F12), focus the Elements panel, and scan the source for unusual attributes. The About section carries a non-standard attribute named notify_true holding a Ba

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-e0f2e6d20e`
- Path: `https://picoctfsolutions.com/picoctf-2024-webdecode`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-webdecode

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
