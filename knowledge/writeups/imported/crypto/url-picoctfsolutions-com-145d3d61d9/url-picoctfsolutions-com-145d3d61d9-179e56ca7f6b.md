# substitution2 picoCTF 2022 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9EFFE5B333C3EE5`
> Repository: url/picoctfsolutions-com-145d3d61d9
> Original path: https://picoctfsolutions.com/picoctf-2022-substitution2
> Source: https://picoctfsolutions.com/picoctf-2022-substitution2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

A substitution cipher with spaces and punctuation stripped must be solved to recover a block of prose ending in the flag. Online solvers can handle the bulk of the decoding, but you’ll need to map the remaining characters manually. Setup Download message.txt Load the ciphertext into a substitution solver such as quipqiup.com. The solver recovers nearly the entire plaintext, but the final line (the flag) includes underscores and digits that may be mangled. Manually align the decoded letters with the ciphertext to reconstruct the flag.

## Concept

A substitution cipher with spaces and punctuation stripped must be solved to recover a block of prose ending in the flag. Online solvers can handle the bulk of the decoding, but you’ll need to map the remaining characters manually. Setup Download message.txt Load the ciphertext into a substitution solver such as quipqiup.com. The solver recovers nearly the entire plaintext, but the final line (the flag) includes underscores and digits that may be mangled. Manually align the decoded letters with the ciphertext to reconstruct the flag.

## Objective

Reproduce the documented solution for substitution2 picoCTF 2022 Solution and recover the flag.

## Prerequisites

- Frequency AnalysisAnalyze letter frequencies in a substitution cipher and interactively build the decryption mapping with auto-filled guesses.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, dcode

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Leverage an automatic solverObservationThe ciphertext is a long block of English-shaped prose with consistent letter substitutions and no spaces. That is a monoalphabetic substitution, and long enough for n-gram frequency analysis in an automated solver to succeed.Tools like quipqiup produce a readable paragraph about offensive competitions. Copy the output and focus on the last sentence (the one men

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-145d3d61d9`
- Path: `https://picoctfsolutions.com/picoctf-2022-substitution2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-substitution2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
