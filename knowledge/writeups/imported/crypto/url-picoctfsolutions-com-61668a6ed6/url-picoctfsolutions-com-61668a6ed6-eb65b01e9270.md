# spelling-quiz picoMini by redpwn Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1144931B1A3D50AC`
> Repository: url/picoctfsolutions-com-61668a6ed6
> Original path: https://picoctfsolutions.com/picomini-by-redpwn-spelling-quiz
> Source: https://picoctfsolutions.com/picomini-by-redpwn-spelling-quiz
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Picoctfsolutions Com 61668 A 6 Ed 6
**Difficulty:** 

## Description

A spelling quiz study guide and flag file were encrypted with the same substitution cipher. Recover the key. Setup Download the encrypted study guide and flag.txt from the challenge page.

## Concept

A spelling quiz study guide and flag file were encrypted with the same substitution cipher. Recover the key. Setup Download the encrypted study guide and flag.txt from the challenge page.

## Objective

Reproduce the documented solution for spelling-quiz picoMini by redpwn Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Analyze the ciphertextObservationThe study guide and flag.txt share one substitution key, and the guide is a long English text. A substitution preserves letter frequencies, so that length is enough for frequency analysis.The study guide is a long English text encrypted with a monoalphabetic substitution cipher - each letter is consistently replaced by exactly one other letter. The large amount of Eng

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-61668a6ed6`
- Path: `https://picoctfsolutions.com/picomini-by-redpwn-spelling-quiz`
- Commit: ``
- URL: https://picoctfsolutions.com/picomini-by-redpwn-spelling-quiz

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
