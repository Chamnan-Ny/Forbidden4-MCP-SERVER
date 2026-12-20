# SUDO MAKE ME A SANDWICH picoCTF 2026 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA942649F9BD9D0E`
> Repository: url/picoctfsolutions-com-41f3c7a7a7
> Original path: https://picoctfsolutions.com/picoctf-2026-sudo-make-me-a-sandwich
> Source: https://picoctfsolutions.com/picoctf-2026-sudo-make-me-a-sandwich
> License: not stated
> Validation: unverified
> Verification: imported
> Category: misc

**Category:** `misc`
**Subcategory:** `encoding`
**Platform:** picoCTF
**Difficulty:** 

## Description

Can you read the flag? I think you can! Setup Launch the challenge instance and SSH in. Check what sudo privileges the current user has.

## Concept

Can you read the flag? I think you can! Setup Launch the challenge instance and SSH in. Check what sudo privileges the current user has.

## Objective

Reproduce the documented solution for SUDO MAKE ME A SANDWICH picoCTF 2026 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Number Base ConverterConvert numbers between binary, octal, decimal, and hexadecimal instantly. Enter any value and see all four bases update in real time.
- Binary CalculatorPerform binary arithmetic (add, subtract, multiply, divide) with copyable outputs in every base.
- Morse Code DecoderDecode Morse code to plain text or encode text to Morse code. Supports all letters, digits, and common punctuation.
- Base64 & Base32 DecoderDecode Base64 and Base32 strings with auto-detection. Multi-layer mode unwraps nested encodings automatically.

## Tools

netcat, python, strings, file, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Check sudo permissionsObservationThe description hints you can read the flag, and gives you SSH access. That is privilege escalation, so start by listing the sudo rules already in place for your user.Run sudo -l. The first move on any sudo box. If a NOPASSWD rule exists for any binary that can shell out (vim, less, find, awk, perl, emacs), GTFOBins has a tested escape sequence.bashsudo -lWhat didn't

**Expected:** reveals hints one step at a time.

**Fallback:** When the rule grants specific binaries rather than ALL or a shell, sudo su and sudo bash both fail outright.

## Source

- Repository: `url/picoctfsolutions-com-41f3c7a7a7`
- Path: `https://picoctfsolutions.com/picoctf-2026-sudo-make-me-a-sandwich`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-sudo-make-me-a-sandwich

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
