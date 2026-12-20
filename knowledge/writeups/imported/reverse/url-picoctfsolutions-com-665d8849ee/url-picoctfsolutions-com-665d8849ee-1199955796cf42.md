# Investigative Reversing 4 picoCTF 2019 Solution - picoctf 2019 investigative reversing 4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A801110923E041A0`
> Repository: url/picoctfsolutions-com-665d8849ee
> Original path: https://picoctfsolutions.com/picoctf-2019-investigative-reversing-4
> Source: https://picoctfsolutions.com/picoctf-2019-investigative-reversing-4
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The final and hardest of the Investigative Reversing series. A C binary LSB-encodes the flag into the pixel bytes of five BMP images, starting at a fixed offset of 2019 bytes into each file. The flag is split across all five, the bits go in little-endian within each byte, and the images are processed in reverse order. Once you read the embedding loop in Ghidra, the extractor is a short Python script.

## Concept

The final and hardest of the Investigative Reversing series. A C binary LSB-encodes the flag into the pixel bytes of five BMP images, starting at a fixed offset of 2019 bytes into each file. The flag is split across all five, the bits go in little-endian within each byte, and the images are processed in reverse order. Once you read the embedding loop in Ghidra, the extractor is a short Python script.

## Objective

Apply the documented picoctf 2019 investigative reversing 4 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The final and hardest of the Investigative Reversing series. A C binary LSB-encodes the flag into the pixel bytes of five BMP images, starting at a fixed offset of 2019 bytes into
- picoctf 2019 investigative reversing 4

## Tools

wget, python, file, ghidra

## Phases

### analysis: Recognize picoctf 2019 investigative reversing 4

The final and hardest of the Investigative Reversing series. A C binary LSB-encodes the flag into the pixel bytes of five BMP images, starting at a fixed offset of 2019 bytes into each file. The flag is split across all five, the bits go in little-endian within each byte, and the images are processed in reverse order. Once you read the embedding loop in Ghidra, the extractor is a short Python script.

### exploitation: picoctf 2019 investigative reversing 4

Apply the documented picoctf 2019 investigative reversing 4 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/mystery
```

### analysis: picoctf 2019 investigative reversing 4 (implementation 2)

Apply the documented picoctf 2019 investigative reversing 4 technique with challenge-specific parameters and inspect the result.

**Expected:** # plus Item01_cp.bmp ... Item05_cp.bmp

### analysis: picoctf 2019 investigative reversing 4 (implementation 3)

Apply the documented picoctf 2019 investigative reversing 4 technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 mystery

## Source

- Repository: `url/picoctfsolutions-com-665d8849ee`
- Path: `https://picoctfsolutions.com/picoctf-2019-investigative-reversing-4`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-investigative-reversing-4

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
