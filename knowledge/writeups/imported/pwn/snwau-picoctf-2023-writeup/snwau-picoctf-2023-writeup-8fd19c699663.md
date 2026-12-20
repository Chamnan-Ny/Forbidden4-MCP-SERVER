# babygame01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77F9FC8B7DEC9586`
> Repository: snwau/picoCTF-2023-Writeup
> Original path: Binary Exploitation/babygame01/babygame01.md
> Source: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Binary%20Exploitation/babygame01/babygame01.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

Category: Binary Exploitation 100 points Tags: #writewhatwhere #outofbounds #integermath #underflow

## Concept

Category: Binary Exploitation 100 points Tags: #writewhatwhere #outofbounds #integermath #underflow

## Objective

Reproduce the documented solution for babygame01 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, pwntools, gdb, checksec, file, ghidra

## Phases

### exploitation: Solution

Plan of attack : 1. Move player position from { 4, 4 } to { 0, -4 }, this underflows the map_buf[] and writes the player's position character over local_aa4 (satisfying the non-zero flag win condition) 2. Solve the round to end the game and test the flag win condition 3. Submit the flag Final pwntools script used in the event : !/usr/bin/env python3 from pwn import * target_elf = ELF("./game") command line support for local, remote and gdb modes if len(sys.argv) > 1: if "remote" in sys.argv: if

## Source

- Repository: `snwau/picoCTF-2023-Writeup`
- Path: `Binary Exploitation/babygame01/babygame01.md`
- Commit: `a0564b2c6a2df9d4aee70d9b635f44655a367300`
- URL: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Binary%20Exploitation/babygame01/babygame01.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
