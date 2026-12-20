# babygame02 picoCTF 2023 Solution - picoctf 2023 babygame02

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-466807EA0A1BCEA4`
> Repository: url/picoctfsolutions-com-786a0ad66b
> Original path: https://picoctfsolutions.com/picoctf-2023-babygame02
> Source: https://picoctfsolutions.com/picoctf-2023-babygame02
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

An extension of babygame01. Use the L command to set your character to 0x70 (the letter p), then move out-of-bounds past the end of the map array to overwrite a single byte of the saved return address, which sits above the array in the same stack frame. This redirects execution into the win() function and prints the flag.

## Concept

An extension of babygame01. Use the L command to set your character to 0x70 (the letter p), then move out-of-bounds past the end of the map array to overwrite a single byte of the saved return address, which sits above the array in the same stack frame. This redirects execution into the win() function and prints the flag.

## Objective

Apply the documented picoctf 2023 babygame02 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- An extension of babygame01. Use the L command to set your character to 0x70 (the letter p), then move out-of-bounds past the end of the map array to overwrite a single byte of the
- picoctf 2023 babygame02

## Tools

pwntools, gdb

## Phases

### analysis: Recognize picoctf 2023 babygame02

An extension of babygame01. Use the L command to set your character to 0x70 (the letter p), then move out-of-bounds past the end of the map array to overwrite a single byte of the saved return address, which sits above the array in the same stack frame. This redirects execution into the win() function and prints the flag.

### exploitation: picoctf 2023 babygame02

Apply the documented picoctf 2023 babygame02 technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 game

### analysis: picoctf 2023 babygame02 (implementation 2)

Apply the documented picoctf 2023 babygame02 technique with challenge-specific parameters and inspect the result.

```bash
pip3
 install
 pwntools
```

## Source

- Repository: `url/picoctfsolutions-com-786a0ad66b`
- Path: `https://picoctfsolutions.com/picoctf-2023-babygame02`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-babygame02

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
