# 6051

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1DDE8F71DB4E337`
> Repository: pwning/public-writeup
> Original path: codegate2018/6051/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/6051/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

We are given a 64-bit ELF binary. It reads a line from stdin and passes it into sub\_1190, which returns true if the input was correct. sub\_1190 is a fairly complex function, but since we know it needs to return true we start from the bottom. It returns true if the result of sub\_1080 matches byte\_202020. This function loops over every byte of its input and outputs a byte or finds a run of characters and outputs a 3-byte sequence: 0x16, run length, character. This matches the behavior of a typical RLE encoder. One weird thing about sub\_1080 is that it also obfuscates the output by passing the run length through a S-box and the characters summed with rand() - 48. Since srand is never called, we know the result of calling rand and we can undo the obfuscation and the RLE encoding. A decoder written in C is included at undo\_rle.c. The output of decoding the RLE data is a stream of ASCII

## Concept

We are given a 64-bit ELF binary. It reads a line from stdin and passes it into sub\_1190, which returns true if the input was correct. sub\_1190 is a fairly complex function, but since we know it needs to return true we start from the bottom. It returns true if the result of sub\_1080 matches byte\_202020. This function loops over every byte of its input and outputs a byte or finds a run of characters and outputs a 3-byte sequence: 0x16, run length, character. This matches the behavior of a typical RLE encoder. One weird thing about sub\_1080 is that it also obfuscates the output by passing the run length through a S-box and the characters summed with rand() - 48. Since srand is never called, we know the result of calling rand and we can undo the obfuscation and the RLE encoding. A decoder written in C is included at undo\_rle.c. The output of decoding the RLE data is a stream of ASCII

## Objective

Reproduce the documented solution for 6051 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 6051 - Reversing Challenge

## Tools

strings

## Phases

### analysis: 6051 - Reversing Challenge

We are given a 64-bit ELF binary. It reads a line from stdin and passes it into sub\_1190, which returns true if the input was correct. sub\_1190 is a fairly complex function, but since we know it needs to return true we start from the bottom. It returns true if the result of sub\_1080 matches byte\_202020. This function loops over every byte of its input and outputs a byte or finds a run of characters and outputs a 3-byte sequence: 0x16, run length, character. This matches the behavior of a typ

Documented artifact:
<REDACTED_FLAG>

**Expected:** 111111100000011111100000000000001111111111011100000011110010100010110000100000010010101101111110111110001010011101001110000000001011000000000010000110011111000000000000000000000001000000110101000011110001111111111111110000111111111111110111111111111111111100100101111100010111001100101101111010111011111110010011111111111111111000000000000100100000000000000000111011011110011010111001011100100111010101111101000000000010000010001100011000110111011110000000

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/6051/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/6051/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
