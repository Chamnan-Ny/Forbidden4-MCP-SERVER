# Annoucement

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9F53AEAC1010562`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Steganography/Annoucement/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/Annoucement/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

A member of the staff is trying to send a message to an accomplice. He used a communication channel that every HeroCTF staff member has access to. Therefore, he had to hide it in plain sight. Can you find it? Format : <REDACTED_FLAG> Author : Log_s

## Concept

A member of the staff is trying to send a message to an accomplice. He used a communication channel that every HeroCTF staff member has access to. Therefore, he had to hide it in plain sight. Can you find it? Format : <REDACTED_FLAG> Author : Log_s

## Objective

Reproduce the documented solution for Annoucement and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up

## Tools

cyberchef

## Phases

### analysis: Write up

When the HeroCTF made it's annoucement, it was done using a nice animated GIF. It was published on twitter and linkdin. https://twitter.com/HeroCTF If you look carefully at the animation on both sides, you could notice that a column of bits are a little bit clearer. Buy playing the video for a few seconds, you will notice another clearer column of bits. They are the same : it's a loop. There are 4 differents lines, that reapeat them selfs. Let's copy the unique part, both horitontally and vertic

**Expected:** 01001000011001010111001001101111011110
11011000100011000101101110001101000111
00100111100101011111011100110011001101
10001101110010001100110111010001111101

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Steganography/Annoucement/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Steganography/Annoucement/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
