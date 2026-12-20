# It is my Birthday picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4119CC36C66DC2D3`
> Repository: url/picoctfsolutions-com-1980467272
> Original path: https://picoctfsolutions.com/picoctf-2021-it-is-my-birthday
> Source: https://picoctfsolutions.com/picoctf-2021-it-is-my-birthday
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

I sent out 2 invitations to my birthday party, but some friends said the links were identical! Upload two different PDF files that share the same MD5 hash to get the flag. Setup Remote Navigate to the challenge URL. bash

## Concept

I sent out 2 invitations to my birthday party, but some friends said the links were identical! Upload two different PDF files that share the same MD5 hash to get the flag. Setup Remote Navigate to the challenge URL. bash

## Objective

Reproduce the documented solution for It is my Birthday picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

wget, strings, file, hashcat, john, git, sage

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Background: Hash Cracking for CTFs separates collision attacks (this challenge) from preimage and password recovery. 1. Step 1Obtain precomputed MD5 collision PDFsObservationThe challenge asks for two different PDFs sharing an MD5 hash, which is the textbook definition of a collision. MD5 has been broken since 2004, so precomputed PDF collision pairs are public and are the fastest route to a valid submission.

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-1980467272`
- Path: `https://picoctfsolutions.com/picoctf-2021-it-is-my-birthday`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-it-is-my-birthday

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
