# Java Code Analysis!?! picoCTF 2023 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AE84F6702B0CF62`
> Repository: url/picoctfsolutions-com-c2184c77aa
> Original path: https://picoctfsolutions.com/picoctf-2023-java-code-analysis
> Source: https://picoctfsolutions.com/picoctf-2023-java-code-analysis
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** picoCTF
**Difficulty:** 

## Description

A Spring Boot REST API issues JWT tokens for authentication. The source code is provided. Find the JWT signing secret, forge a token with an elevated role claim, and use it to access the admin-only endpoint that reveals the flag. Setup Find source code on CyLab Security Academy Download and unzip the source code. Get the files from the challenge page on CyLab Security Academy (formerly play.picoctf.org). Start the web application as instructed or connect to the provided URL. Optionally install the jwt-cli tool or use jwt.io to inspect tokens. bash bash

## Concept

picoCTF 2023 Web Exploitation Medium Exploit an authentication vulnerability in a Java web API to gain admin-level access and retrieve the flag. Published: April 26, 2023 Updated: October 27, 2026 Mark as solved Open the challenge (opens CyLab Academy in a new tab)

## Objective

Reproduce the documented solution for Java Code Analysis!?! picoCTF 2023 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

burpsuite, curl, python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Find the JWT secret in the source codeObservationThe challenge hands over the full Spring Boot source. Grep it for JWT secret keywords across the Java and config files first, since a hardcoded credential is the likeliest bug when the source is given to you.Look in the security package for a SecretGenerator class. The code tries to read the signing key out of a file, and the catch block that handles a

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-c2184c77aa`
- Path: `https://picoctfsolutions.com/picoctf-2023-java-code-analysis`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-java-code-analysis

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
