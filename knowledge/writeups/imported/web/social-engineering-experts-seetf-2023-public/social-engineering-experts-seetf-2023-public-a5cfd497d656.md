# WASMabism

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-82CCD40EEE417FF2`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/wasmabism/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/wasmabism/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Down with the JS empire! Note: the target page is http://wasm.web.seetf.sg:1337.

## Concept

Down with the JS empire! Note: the target page is http://wasm.web.seetf.sg:1337.

## Objective

Reproduce the documented solution for WASMabism and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

1. Use solve/find.js to find a Unicode character such that when .toLowerCase() is called on it, it expands to 2 characters instead of 1. The script yields the following result: 2. Use this to bypass the length check and use the buffer overflow to overwrite the funcPtr. This allows us to set censor as the function to be called for the first iteration, giving us the < character needed for XSS. Function pointers in WebAssembly are not addresses, but indices into a table of functions. The table is i

**Expected:** İ 304

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/wasmabism/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/wasmabism/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
