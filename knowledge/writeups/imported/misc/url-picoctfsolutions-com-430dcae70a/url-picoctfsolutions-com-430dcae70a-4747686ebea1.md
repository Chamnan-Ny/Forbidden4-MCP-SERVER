# SansAlpha picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC42F289C0338485`
> Repository: url/picoctfsolutions-com-430dcae70a
> Original path: https://picoctfsolutions.com/picoctf-2024-sansalpha
> Source: https://picoctfsolutions.com/picoctf-2024-sansalpha
> License: not stated
> Validation: unverified
> Verification: imported
> Category: misc

**Category:** `misc`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** 

## Description

The Multiverse is within your grasp! Unfortunately, the server that contains the secrets of the multiverse is in a universe where keyboards only have numbers and (most) symbols. Setup Keyboard-restricted shell SSH to mimas.picoctf.net on port with password . Experiment with the restricted shell to learn which characters it accepts and how it responds to your input.

## Concept

The Multiverse is within your grasp! Unfortunately, the server that contains the secrets of the multiverse is in a universe where keyboards only have numbers and (most) symbols. Setup Keyboard-restricted shell SSH to mimas.picoctf.net on port with password . Experiment with the restricted shell to learn which characters it accepts and how it responds to your input.

## Objective

Reproduce the documented solution for SansAlpha picoCTF 2024 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Number Base ConverterConvert numbers between binary, octal, decimal, and hexadecimal instantly. Enter any value and see all four bases update in real time.
- Binary CalculatorPerform binary arithmetic (add, subtract, multiply, divide) with copyable outputs in every base.
- Morse Code DecoderDecode Morse code to plain text or encode text to Morse code. Supports all letters, digits, and common punctuation.
- Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Tools

curl, netcat, python, strings, file, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The Linux CLI for CTF guide covers the bash parameter-expansion and globbing tricks this challenge forces you to lean on, plus the standard kit for harvesting characters out of error messages. 1. Step 1Capture an error message into a variableObservationThe shell rejects every letter you type, so the only letters available are the ones it prints itself. Trap a predictable error message into a variable and inde

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-430dcae70a`
- Path: `https://picoctfsolutions.com/picoctf-2024-sansalpha`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-sansalpha

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
