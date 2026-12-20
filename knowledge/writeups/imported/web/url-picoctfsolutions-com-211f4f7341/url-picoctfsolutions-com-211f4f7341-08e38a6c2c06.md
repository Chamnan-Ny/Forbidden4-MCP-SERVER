# Pachinko Revisited picoCTF 2025 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F5ECE2D6A98E5B91`
> Repository: url/picoctfsolutions-com-211f4f7341
> Original path: https://picoctfsolutions.com/picoctf-2025-pachinko-revisited
> Source: https://picoctfsolutions.com/picoctf-2025-pachinko-revisited
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

Flag two requires exploiting a WASM-compiled CPU simulator. The nand_checker program validates circuits, but its bounds check can be bypassed to overwrite program instructions mid-execution and trigger the hidden flag routine. Setup Download server source Complete Pachinko (flag one) first to understand the nand_checker circuit format. Download the server source and decompile the WASM binary. This walkthrough uses wasm2c plus a text editor for the analysis (Ghidra with the WASM plugin is the GUI alternative if you prefer the navigator). Identify all port addresses by grepping the decompiled C for repeated 16-bit constants used in load/store pairs - the recurring addresses are PC, data in/out, clock, reset, write enable, halt, and the flag port. bash bash bash bash bash bash

## Concept

Flag two requires exploiting a WASM-compiled CPU simulator. The nand_checker program validates circuits, but its bounds check can be bypassed to overwrite program instructions mid-execution and trigger the hidden flag routine. Setup Download server source Complete Pachinko (flag one) first to understand the nand_checker circuit format. Download the server source and decompile the WASM binary. This walkthrough uses wasm2c plus a text editor for the analysis (Ghidra with the WASM plugin is the GUI alternative if you prefer the navigator). Identify all port addresses by grepping the decompiled C for repeated 16-bit constants used in load/store pairs - the recurring addresses are PC, data in/out, clock, reset, write enable, halt, and the flag port. bash bash bash bash bash bash

## Objective

Reproduce the documented solution for Pachinko Revisited picoCTF 2025 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Useful tools for Web Exploitation

## Tools

wget, python, pwntools, strings, file, ghidra, ida, radare2, dig

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The decompilation phase leans heavily on the Ghidra Reverse Engineering guide , and the instruction-overwrite primitive is conceptually a cousin of the chains in the ROP without libc post both turn an arbitrary write into controlled execution. 1. Step 1Reverse the WASM CPU simulatorObservationThe server ships a .wasm binary implementing a custom CPU. Lift it to readable C or WAT with wasm2c or wasm2wat, then

**Expected:** reveals hints one step at a time.

### exploitation: Useful tools for Web Exploitation

URL Encoder / DecoderEncode and decode URL-encoded (percent-encoded) strings. Useful for web exploitation challenges involving query parameters, form data, and HTTP headers. JWT DecoderDecode JSON Web Tokens and inspect the header, payload, and signature. Useful for web exploitation challenges. Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Source

- Repository: `url/picoctfsolutions-com-211f4f7341`
- Path: `https://picoctfsolutions.com/picoctf-2025-pachinko-revisited`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-pachinko-revisited

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
