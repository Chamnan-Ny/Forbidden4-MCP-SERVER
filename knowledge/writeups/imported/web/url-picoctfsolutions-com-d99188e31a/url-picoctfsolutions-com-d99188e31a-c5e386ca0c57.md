# noted picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46E627EB1FAE5981`
> Repository: url/picoctfsolutions-com-d99188e31a
> Original path: https://picoctfsolutions.com/picoctf-2022-noted
> Source: https://picoctfsolutions.com/picoctf-2022-noted
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** picoCTF
**Difficulty:** 

## Description

A note-taking app with an admin bot. The catch that makes this hard: the XSS is self-XSS (you can only ever view your own notes, so your script runs in your own session, not the admin's), and the app has CSRF protection on the sensitive actions. The flag lives in the admin bot's own note. The real solution is a multi-window client-side attack: log the bot into your account via login CSRF, then read the admin's flag note out of a second window with your stored XSS. Setup Register an account and confirm you can only see your own notes (self-XSS), and that note rendering executes injected script. Find the login form and check whether the LOGIN action has CSRF protection (it does not, which is the lever). Set up a public listener (webhook.site / ngrok) to receive the exfiltrated flag text. bash bash

## Concept

A note-taking app with an admin bot. The catch that makes this hard: the XSS is self-XSS (you can only ever view your own notes, so your script runs in your own session, not the admin's), and the app has CSRF protection on the sensitive actions. The flag lives in the admin bot's own note. The real solution is a multi-window client-side attack: log the bot into your account via login CSRF, then read the admin's flag note out of a second window with your stored XSS. Setup Register an account and confirm you can only see your own notes (self-XSS), and that note rendering executes injected script. Find the login form and check whether the LOGIN action has CSRF protection (it does not, which is the lever). Set up a public listener (webhook.site / ngrok) to receive the exfiltrated flag text. bash bash

## Objective

Reproduce the documented solution for noted picoCTF 2022 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

strings

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand why plain cookie theft does not workObservationThe XSS is self-XSS: notes render only in their owner's session, and the flag lives in the admin's note. Direct cookie theft fails, because your script never runs in the admin's session and their cookie is probably HttpOnly anyway.The XSS is self-XSS: your stored script only ever runs when YOU view YOUR note, in your own session. The admin nev

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-d99188e31a`
- Path: `https://picoctfsolutions.com/picoctf-2022-noted`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-noted

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
