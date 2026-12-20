# Monster (Survey)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A59F6043442E320D`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: minecraft/monster.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/minecraft/monster.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

At the end of the survey, we are given this text: This is the guard who was knocked out:

## Concept

Key extraction. The spell ANTIPINKMONSTER! is exactly 16 ASCII characters (16 bytes, or 128 bits): Ciphertext formatting. Reading the signs line by line across both boards gives 96 hex characters: This totals 96 hex characters, or 48 bytes (3 × 16 bytes). Algorithm identification. A 16-byte key paired with a 48-byte ciphertext and no Initialization Vector (IV) points to AES-128-ECB.

## Objective

Reproduce the documented solution for Monster (Survey) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: The survey's hidden text
- Step 2: Reading the signs
- Step 3: Cryptographic analysis

## Tools

python, pycryptodome

## Phases

### analysis: Step 1: The survey's hidden text

At the end of the survey, we are given this text: This is the guard who was knocked out:

**Expected:** Thanks for filling out the survey... But why is this a Minecraft Challenge?
Rumors say the Guard protecting the Gate got knocked out!
And someone is trying to break the Gate? You should check on it!
You might need this spell against the Monster: "ANTIPINKMONSTER!"

### analysis: Step 2: Reading the signs

Going through the gate and parkour-ing across various blocks, we find two wooden signs placed side by side on purpur pillars. They display a sequence of hexadecimal characters:

**Expected:** [Left Sign]               [Right Sign]
E27D802A74858C4           E2A2837F71ABFD7
CBE44A750141244           26DCF3513E2926E
72DDAEAE661BF45           048683E4878146C
8786A2

### analysis: Step 3: Cryptographic analysis

Key extraction. The spell ANTIPINKMONSTER! is exactly 16 ASCII characters (16 bytes, or 128 bits): Ciphertext formatting. Reading the signs line by line across both boards gives 96 hex characters: This totals 96 hex characters, or 48 bytes (3 × 16 bytes). Algorithm identification. A 16-byte key paired with a 48-byte ciphertext and no Initialization Vector (IV) points to AES-128-ECB.

**Expected:** Key (hex): 414E544950494E4B4D4F4E5354455221

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `minecraft/monster.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/minecraft/monster.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
