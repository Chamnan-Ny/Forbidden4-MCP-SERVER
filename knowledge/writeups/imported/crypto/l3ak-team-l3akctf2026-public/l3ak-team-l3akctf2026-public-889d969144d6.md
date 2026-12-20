# Isaac's Kaleidoscope Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D200AD68C8C0331C`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: crypto/Isaacs-Kaleidoscope/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/crypto/Isaacs-Kaleidoscope/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

We are provided with a web-based GUI which performs a custom fractal encryption scheme. In this scheme, we can enter up to 200 characters and see some very colorfully rendered fractals which "encrypt" our message. Through some testing with various inputs, we can see that every 16 characters produces a new fractal image, leading us to the conclusion that every 16-bytes is independently encrypted into a fractal. We can also see that with no input, there are 4 fractal images, so we can conclude that the flag is likely being appended to our input before fractal encryption. Thus we essentially have fractal block cipher in ECB mode, which is susceptible to a chosen-prefix oracle attack (similar to

## Concept

We are provided with a web-based GUI which performs a custom fractal encryption scheme. In this scheme, we can enter up to 200 characters and see some very colorfully rendered fractals which "encrypt" our message. Through some testing with various inputs, we can see that every 16 characters produces a new fractal image, leading us to the conclusion that every 16-bytes is independently encrypted into a fractal. We can also see that with no input, there are 4 fractal images, so we can conclude that the flag is likely being appended to our input before fractal encryption. Thus we essentially have fractal block cipher in ECB mode, which is susceptible to a chosen-prefix oracle attack (similar to

## Objective

Reproduce the documented solution for Isaac's Kaleidoscope Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: Suvoni

## Phases

### analysis: Author: Suvoni

We are provided with a web-based GUI which performs a custom fractal encryption scheme. In this scheme, we can enter up to 200 characters and see some very colorfully rendered fractals which "encrypt" our message. Through some testing with various inputs, we can see that every 16 characters produces a new fractal image, leading us to the conclusion that every 16-bytes is independently encrypted into a fractal. We can also see that with no input, there are 4 fractal images, so we can conclude tha

**Expected:** AAAAAAAAAAAAAAA
...
AAAAAAAAAAAAAAAL
...
AAAAAAAAAAAAAAAa
AAAAAAAAAAAAAAAb
...
AAAAAAAAAAAAAAAL
...
...
AAAAAAAAAAAAAA + recovered + candidate

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `crypto/Isaacs-Kaleidoscope/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/crypto/Isaacs-Kaleidoscope/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
