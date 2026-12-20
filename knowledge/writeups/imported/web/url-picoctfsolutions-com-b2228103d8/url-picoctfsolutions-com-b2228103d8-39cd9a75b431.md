# SOAP picoCTF 2023 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E7A6D9EAB44B99E2`
> Repository: url/picoctfsolutions-com-b2228103d8
> Original path: https://picoctfsolutions.com/picoctf-2023-soap
> Source: https://picoctfsolutions.com/picoctf-2023-soap
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** picoCTF
**Difficulty:** 

## Description

The SOAP stock-check endpoint fails to sanitize XML entities. Inject an external entity to have the backend disclose /etc/passwd. Setup Install Burp Community, configure your browser to use the Burp proxy, and accept the Burp CA so HTTPS targets work. In Burp Proxy, turn Intercept on. Click any Details button on the challenge site and the POST stops in your hands. Right-click the intercepted request and Send to Repeater so you can iterate without re-clicking the page. bash bash

## Concept

The SOAP stock-check endpoint fails to sanitize XML entities. Inject an external entity to have the backend disclose /etc/passwd. Setup Install Burp Community, configure your browser to use the Burp proxy, and accept the Burp CA so HTTPS targets work. In Burp Proxy, turn Intercept on. Click any Details button on the challenge site and the POST stops in your hands. Right-click the intercepted request and Send to Repeater so you can iterate without re-clicking the page. bash bash

## Objective

Reproduce the documented solution for SOAP picoCTF 2023 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, curl, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. XXE in a SOAP endpoint, classic web-app territory. The web challenges and real-world bug patterns guide covers XXE, SSRF, and the family of XML-driven server bugs in more depth. 1. Step 1Set up Burp and intercept the requestObservationThe target is a SOAP endpoint that accepts XML, so the attack means editing the raw request body to add a crafted DOCTYPE. An interception proxy such as Burp is the standard way

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-b2228103d8`
- Path: `https://picoctfsolutions.com/picoctf-2023-soap`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-soap

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
