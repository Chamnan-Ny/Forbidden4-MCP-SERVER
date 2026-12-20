# head-dump picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD2E13487DE00C05`
> Repository: url/picoctfsolutions-com-0b44a7e2e0
> Original path: https://picoctfsolutions.com/picoctf-2025-head-dump
> Source: https://picoctfsolutions.com/picoctf-2025-head-dump
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** picoCTF
**Difficulty:** 

## Description

The picoCTF News blog exposes an API reference that includes a /heapdump endpoint. Download the Java heap dump and search it for picoCTF. Setup Web Browse to the API Documentation article on the blog. It links to /api-docs , which opens a Swagger UI listing every available endpoint. Under the Diagnosing API section you will see the /heapdump entry. Expand the /heapdump entry and click "Try it out", then "Execute" - or run curl manually - to download the heap dump file (expect tens to hundreds of MB). Confirm the format with file heapdump and head -c 32 heapdump | xxd . You should see the HPROF magic header JAVA PROFILE 1.0.2 . bash bash bash

## Concept

The picoCTF News blog exposes an API reference that includes a /heapdump endpoint. Download the Java heap dump and search it for picoCTF. Setup Web Browse to the API Documentation article on the blog. It links to /api-docs , which opens a Swagger UI listing every available endpoint. Under the Diagnosing API section you will see the /heapdump entry. Expand the /heapdump entry and click "Try it out", then "Execute" - or run curl manually - to download the heap dump file (expect tens to hundreds of MB). Confirm the format with file heapdump and head -c 32 heapdump | xxd . You should see the HPROF magic header JAVA PROFILE 1.0.2 . bash bash bash

## Objective

Reproduce the documented solution for head-dump picoCTF 2025 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, curl, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Misconfigured Spring Boot Actuator is one of the all-time greatest hits in real bug bounty work; the Web Challenges and Real-World Bug Patterns guide catalogs the same pattern alongside other server-side info-leak primitives. The Burp Suite for picoCTF guide explains the HTTP history filter and Repeater workflow that turn a Spring header leak into a one-minute solve. 1. Step 1Hit the hidden endpointObservatio

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-0b44a7e2e0`
- Path: `https://picoctfsolutions.com/picoctf-2025-head-dump`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-head-dump

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
