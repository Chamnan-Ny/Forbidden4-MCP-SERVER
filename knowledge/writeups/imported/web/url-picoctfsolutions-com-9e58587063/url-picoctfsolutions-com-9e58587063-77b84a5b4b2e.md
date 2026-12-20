# secure-email-service picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6336B07DB0CD1462`
> Repository: url/picoctfsolutions-com-9e58587063
> Original path: https://picoctfsolutions.com/picoctf-2025-secure-email-service
> Source: https://picoctfsolutions.com/picoctf-2025-secure-email-service
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

A Flask email service signs messages with S/MIME. Chain four bugs - email header injection, Mersenne Twister RNG cracking, MIME boundary injection, and UTF-7 XSS - to make the admin bot sign and view a malicious HTML email, then steal the flag from localStorage. Setup Find secure-email-service.tar on CyLab Security Academy Unpack and run the Docker stack locally: tar -xvf secure-email-service.tar && docker compose up --build . Local debugging is faster than poking the remote instance because you can print() from the Flask app. Log in as user@ses with the provided credentials and walk the send/reply flow once so you know exactly which form fields you control. Open app/views.py (or equivalent) and search for Subject , boundary , and the admin-bot URL handler. Note the exact line where the subject string is concatenated into the email and where random.randrange is called. bash bash bash bas

## Concept

A Flask email service signs messages with S/MIME. Chain four bugs - email header injection, Mersenne Twister RNG cracking, MIME boundary injection, and UTF-7 XSS - to make the admin bot sign and view a malicious HTML email, then steal the flag from localStorage. Setup Find secure-email-service.tar on CyLab Security Academy Unpack and run the Docker stack locally: tar -xvf secure-email-service.tar && docker compose up --build . Local debugging is faster than poking the remote instance because you can print() from the Flask app. Log in as user@ses with the provided credentials and walk the send/reply flow once so you know exactly which form fields you control. Open app/views.py (or equivalent) and search for Subject , boundary , and the admin-bot URL handler. Note the exact line where the subject string is concatenated into the email and where random.randrange is called. bash bash bash bas

## Objective

Reproduce the documented solution for secure-email-service picoCTF 2025 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

sqlmap, python, strings, radare2, git, docker, z3

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Big-picture before the steps: the admin bot logs itself in automatically whenever you trigger it, and the flag lives in that logged-in admin's browser localStorage. Everything below is in service of getting JavaScript to run inside the admin's post-login session so it can read that key and ship it to your collector. 1. Step 1Inject a From header via the subject fieldObservationThe server concatenates the subj

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-9e58587063`
- Path: `https://picoctfsolutions.com/picoctf-2025-secure-email-service`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-secure-email-service

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
