# Terminal Challenge - Reverse Engineering

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61A06F278230DFFB`
> Repository: hackthebox/business-ctf-2025
> Original path: mobile/terminal/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/mobile/terminal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

This challenge involves reverse engineering a terminal emulator that simulates a C2 (Command and Control) interface. The goal is to find the hidden flag by analyzing the application's code and functionality.

## Concept

This challenge involves reverse engineering a terminal emulator that simulates a C2 (Command and Control) interface. The goal is to find the hidden flag by analyzing the application's code and functionality.

## Objective

Reproduce the documented solution for Terminal Challenge - Reverse Engineering and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution Steps

## Tools

file

## Phases

### exploitation: Solution Steps

1. Code Analysis Examine terminal_controller.dart to find C2 mode password Analyze commands.dart to understand flag encryption mechanism 2. Exploitation Activate C2 mode using discovered password: <REDACTED_SECRET> w0w_y0u_f0und_m3 Use get-secret command to trigger decryption: get-secret

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `mobile/terminal/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/mobile/terminal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
