# Cereal Killer 01 (reverse engineering)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5F79D302022EB9A`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/re_cereal_killer_01/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/re_cereal_killer_01/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

How well do you know your DEADFACE hackers? Test your trivia knowledge of our beloved friends at our favorite hactivist collective! We’ll start with bumpyhassan. Even though he grates on TheZeal0t a bit, we find him to be absolutely ADORKABLE!!! Choose one of the binaries below to test your BH trivia knowledge. Enter the flag in the format: <REDACTED_FLAG>. You are given a binary file.

## Concept

How well do you know your DEADFACE hackers? Test your trivia knowledge of our beloved friends at our favorite hactivist collective! We’ll start with bumpyhassan. Even though he grates on TheZeal0t a bit, we find him to be absolutely ADORKABLE!!! Choose one of the binaries below to test your BH trivia knowledge. Enter the flag in the format: <REDACTED_FLAG>. You are given a binary file.

## Objective

Reproduce the documented solution for Cereal Killer 01 (reverse engineering) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, cyberchef

## Phases

### exploitation: Solution

Run the binary to see what it does: Using strings on the binary we find an interesting string of text I&_9a%mx_tRmE4D3DmYw_9fbo6rd_aFcRbE,D.D>Y[!]!'!q I tried using CyberChef magic but got nothing. Looked at the code in dogbolt and found that the flag is shifted. We can take the ciphertext we found and remove every other letter to get the flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/re_cereal_killer_01/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/re_cereal_killer_01/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
