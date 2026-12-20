# Some Assembly Required 1 picoCTF 2021 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F33601921A93FB84`
> Repository: url/picoctfsolutions-com-8d5535ab2c
> Original path: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-1
> Source: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

What is in this web assembly? Find the flag hidden in the WASM module loaded by the challenge page. Setup Remote Open the challenge URL in your browser with DevTools open. bash

## Concept

What is in this web assembly? Find the flag hidden in the WASM module loaded by the challenge page. Setup Remote Open the challenge URL in your browser with DevTools open. bash

## Objective

Reproduce the documented solution for Some Assembly Required 1 picoCTF 2021 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

gdb, strings, file, ghidra, dig, python

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Find and download the WASM binaryObservationThe challenge mentions WebAssembly compilation and points at a live site. The flag-checking logic ships as a .wasm asset the browser fetches and runs, so the Network tab is where to intercept it.Open DevTools > Network and reload. Look for a request with Content-Type application/wasm or a .wasm URL. If no .wasm request appears, search the page source (Ctrl+

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Download the WASM file from the Network tabObservationThe page loads a WebAssembly module at runtime. Intercept that network request in DevTools to capture the .wasm binary, then analyze it offline.In DevTools > Network, reload the page and look for a request with Content-Type application/wasm or a .wasm extension. Right-click and save the file.Learn moreUnlike Some Assembly Required 1, the flag in t

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-8d5535ab2c`
- Path: `https://picoctfsolutions.com/picoctf-2021-some-assembly-required-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-1
- Source: https://picoctfsolutions.com/picoctf-2021-some-assembly-required-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
