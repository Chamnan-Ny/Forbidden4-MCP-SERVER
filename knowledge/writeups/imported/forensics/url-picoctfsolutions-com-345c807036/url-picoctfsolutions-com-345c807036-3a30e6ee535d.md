# Glory of the Garden picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BF58258164DCA97A`
> Repository: url/picoctfsolutions-com-345c807036
> Original path: https://picoctfsolutions.com/picoctf-2019-glory-of-the-garden
> Source: https://picoctfsolutions.com/picoctf-2019-glory-of-the-garden
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Here is a garden. See if you can find what is growing in it. Download garden.jpg. Setup Download garden.jpg from the challenge page.

## Concept

Here is a garden. See if you can find what is growing in it. Download garden.jpg. Setup Download garden.jpg from the challenge page.

## Objective

Reproduce the documented solution for Glory of the Garden picoCTF 2019 Solution and recover the flag.

## Prerequisites

- Strings ExtractorPull printable text from any binary, library, or image. ASCII and UTF-16 detection, configurable minimum length, flag-like highlight, no command line needed.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, binwalk, exiftool, steghide, zsteg

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. The Introduction to Steganography Tools covers the tools used in this challenge and explains when to reach for each one. 1. Step 1Search for printable strings in the imageObservationThe challenge gives a JPEG and hints that something is 'growing' in it. That points at data appended past the End of Image marker, where viewers stop reading, so strings is the tool for pulling out any hidden ASCII.The flag is app

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-345c807036`
- Path: `https://picoctfsolutions.com/picoctf-2019-glory-of-the-garden`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-glory-of-the-garden

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
