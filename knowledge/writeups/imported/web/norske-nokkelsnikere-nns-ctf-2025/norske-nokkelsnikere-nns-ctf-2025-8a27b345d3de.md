# web-hacker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D470CD4421D4C0C1`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: writeups/beginner/web-hacker/Davidslingshot/README.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/beginner/web-hacker/Davidslingshot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

Never hacked a website before? This is your guide. We are provided with a basic web XSS challenge where we need to exfiltrate cookies.

## Concept

Never hacked a website before? This is your guide. We are provided with a basic web XSS challenge where we need to exfiltrate cookies.

## Objective

Reproduce the documented solution for web-hacker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 💣 Payload
- ⚡ Why `onerror`?

## Phases

### analysis: 💣 Payload

We create the following payload: When injected, this payload executes in the victim’s browser and leaks cookies to our webhook.

Documented artifact:

### analysis: ⚡ Why `onerror`?

onerror is an attribute that runs JavaScript when the image fails to load. So instead of showing a broken image, the browser executes whatever is inside. Example test payload: Steps: 1. Browser tries to load x → fails. 2. onerror handler runs → alert(1) pops up. ✅ Final combo: → predictable src="x" → guaranteed fail onerror="..." → guaranteed JS execution

Documented artifact:

**Expected:** showing a broken image, the browser executes whatever is inside.

**Fallback:** when the image fails to load.

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `writeups/beginner/web-hacker/Davidslingshot/README.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/beginner/web-hacker/Davidslingshot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
