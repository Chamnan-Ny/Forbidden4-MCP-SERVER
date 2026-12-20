# Some Assembly Required 3 picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-12DC15D7BF7C4A53`
> Repository: url/picoctfsolutions-com-b676f5db2d
> Original path: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-3
> Source: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-3
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

This challenge extends Some Assembly Required 2 by adding a rotating XOR key. The WASM module encodes the flag with a 5-byte XOR key applied cyclically, then stores the ciphertext in the data segment. Find the key and the ciphertext, then XOR them together to recover the flag. Setup Remote Open the challenge URL with DevTools, download the WASM file from the Network tab. bash

## Concept

This challenge extends Some Assembly Required 2 by adding a rotating XOR key. The WASM module encodes the flag with a 5-byte XOR key applied cyclically, then stores the ciphertext in the data segment. Find the key and the ciphertext, then XOR them together to recover the flag. Setup Remote Open the challenge URL with DevTools, download the WASM file from the Network tab. bash

## Objective

Reproduce the documented solution for Some Assembly Required 3 picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

python, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Decompile the WASM and locate the encoding logicObservationThe description mentions a rotating XOR key and a WASM module. Decompile with wasm2wat and wasm-decompile to read the copy_char function, which holds both the key bytes and the XOR index formula.Convert the WASM to WAT (or use wasm-decompile for readable pseudocode), then inspect the copy_char function. Compared to Some Assembly Required 2, y

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-b676f5db2d`
- Path: `https://picoctfsolutions.com/picoctf-2021-some-assembly-required-3`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-3

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
