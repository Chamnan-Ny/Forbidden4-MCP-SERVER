# substitution0 picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D933C93967901414`
> Repository: url/picoctfsolutions-com-c0006fcf7f
> Original path: https://picoctfsolutions.com/picoctf-2022-substitution0
> Source: https://picoctfsolutions.com/picoctf-2022-substitution0
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

A monoalphabetic cipher includes its key at the top of the file. Once you map each ciphertext letter back through the key, the hidden flag drops out immediately. Setup Download message.txt Download message.txt and open it; the file contains the substitution key followed by the ciphertext. Have Python (or our Frequency Analysis tool) ready to apply the key.

## Concept

A monoalphabetic cipher includes its key at the top of the file. Once you map each ciphertext letter back through the key, the hidden flag drops out immediately. Setup Download message.txt Download message.txt and open it; the file contains the substitution key followed by the ciphertext. Have Python (or our Frequency Analysis tool) ready to apply the key.

## Objective

Reproduce the documented solution for substitution0 picoCTF 2022 Solution and recover the flag.

## Prerequisites

- Frequency AnalysisAnalyze letter frequencies in a substitution cipher and interactively build the decryption mapping with auto-filled guesses.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Derive the mappingObservationmessage.txt opens with a 26-character permutation of the alphabet before the ciphertext. That is a keyed monoalphabetic substitution, and reversing the key lookup gives the plaintext directly.Because the key lists ciphertext letters in order of plaintext A-Z, you simply look up each encrypted character's index in the key and pull the corresponding letter from the alphabet

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-c0006fcf7f`
- Path: `https://picoctfsolutions.com/picoctf-2022-substitution0`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-substitution0

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
