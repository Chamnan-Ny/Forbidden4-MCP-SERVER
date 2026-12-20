# Some Assembly Required 4 picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-228C1343E05C04D8`
> Repository: url/picoctfsolutions-com-a3e2424192
> Original path: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-4
> Source: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-4
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

WASM with more complex obfuscation. Multiple layers of transformation are applied to your input before the comparison. Reverse all layers to find the flag. Setup Remote Open the challenge URL with DevTools, download the WASM file from the Network tab. bash

## Concept

WASM with more complex obfuscation. Multiple layers of transformation are applied to your input before the comparison. Reverse all layers to find the flag. Setup Remote Open the challenge URL with DevTools, download the WASM file from the Network tab. bash

## Objective

Reproduce the documented solution for Some Assembly Required 4 picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

python, gdb, strings, file, ghidra, dig, frida

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Static analysis: decompile and locate the comparisonObservationThis is WASM with several transformation layers stacked. Decompile to WAT first and grep for comparison instructions, so the whole pipeline is mapped before any reversal starts.Try static analysis first - it is often faster and tells you exactly what the WASM is doing. Decompile to WAT, then search for the comparison instruction the valid

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-a3e2424192`
- Path: `https://picoctfsolutions.com/picoctf-2021-some-assembly-required-4`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-4

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
