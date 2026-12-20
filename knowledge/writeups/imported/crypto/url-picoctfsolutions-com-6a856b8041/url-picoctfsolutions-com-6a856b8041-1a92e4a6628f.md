# substitution1 picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3756920E2C52D45`
> Repository: url/picoctfsolutions-com-6a856b8041
> Original path: https://picoctfsolutions.com/picoctf-2022-substitution1
> Source: https://picoctfsolutions.com/picoctf-2022-substitution1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** picoCTF
**Difficulty:** 

## Description

A basic substitution cipher using punctuation clues can be quickly decoded with online tools. Extract the flag from the plaintext paragraph. Setup Download message.txt Feed the ciphertext into quipqiup.com (or another substitution solver). Copy the generated plaintext and look for picoCTF{...} near the end.

## Concept

A basic substitution cipher using punctuation clues can be quickly decoded with online tools. Extract the flag from the plaintext paragraph. Setup Download message.txt Feed the ciphertext into quipqiup.com (or another substitution solver). Copy the generated plaintext and look for picoCTF{...} near the end.

## Objective

Reproduce the documented solution for substitution1 picoCTF 2022 Solution and recover the flag.

## Prerequisites

- Frequency AnalysisAnalyze letter frequencies in a substitution cipher and interactively build the decryption mapping with auto-filled guesses.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Let quipqiup do the heavy liftingObservationmessage.txt keeps its spaces and punctuation while scrambling only the letters, which is the signature of a monoalphabetic substitution. An automated solver like quipqiup exploits the word shapes and recovers the key in seconds.Because the text retains spaces/punctuation, an automated solver recovers the entire sentence without manual tweaking.What didn't w

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-6a856b8041`
- Path: `https://picoctfsolutions.com/picoctf-2022-substitution1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-substitution1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
