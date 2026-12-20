# The Wisdom of Knox (stego)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-41930D6EF9F02462`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/stego_the_wisdom_of_knox/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_the_wisdom_of_knox/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

by William Knox, 1789 – 1825 I. Oh, why should the spirit of mortal be proud? Like a swift-fleeing meteor, a fast-flying cloud, A flash of the Lightning, a break of the wave, Man passes from life to his rest in the grave. II. The leaves of the oak and the willow shall fade, Be scattered around and together be laid; And the young and the old, and the low and the high, Shall molder to dust and together shall lie. III. The infant, a mother attended and, loved, The mother, that infant’s affection who proved, The husband, that mother and infant who blessed, Each, all, are away to their dwellings of rest. IV. The maid, on whose cheek, on whose brow, in whose eye, Shone beauty and pleasure––her tri

## Concept

by William Knox, 1789 – 1825 I. Oh, why should the spirit of mortal be proud? Like a swift-fleeing meteor, a fast-flying cloud, A flash of the Lightning, a break of the wave, Man passes from life to his rest in the grave. II. The leaves of the oak and the willow shall fade, Be scattered around and together be laid; And the young and the old, and the low and the high, Shall molder to dust and together shall lie. III. The infant, a mother attended and, loved, The mother, that infant’s affection who proved, The husband, that mother and infant who blessed, Each, all, are away to their dwellings of rest. IV. The maid, on whose cheek, on whose brow, in whose eye, Shone beauty and pleasure––her tri

## Objective

Reproduce the documented solution for The Wisdom of Knox (stego) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Introduction

## Tools

file, cyberchef

## Phases

### analysis: Introduction

by William Knox, 1789 – 1825 I. Oh, why should the spirit of mortal be proud? Like a swift-fleeing meteor, a fast-flying cloud, A flash of the Lightning, a break of the wave, Man passes from life to his rest in the grave. II. The leaves of the oak and the willow shall fade, Be scattered around and together be laid; And the young and the old, and the low and the high, Shall molder to dust and together shall lie. III. The infant, a mother attended and, loved, The mother, that infant’s affection wh

Documented artifact:
You are given a text file that contains the entire poem.

## Solution

The attached file is  a text file with the entire poem and code at the very bottom.
`Infra vexillum secretum est`
`heP3fXSv8WpeAaBwXNnKv1xjUDfdauBjhVhMwjxnFPfQ2Zin4gKXN7o5pKjxYdotNz5ern57Dk2xX`

Infra vexillum secretum est means `Below is the secret flag` in Latin.

Using [CyberChef](https://gchq.github.io/CyberChef/) magic on `heP3fXSv8WpeAaBwXNnKv1xjUDfdauBjhVhMwjxnFPfQ2Zin4gKXN7o5pKjxYdotNz5ern57Dk2xX` we get the flag.

  

## Flag

**`<REDACTED_FLAG>`**

## Tools

- [CyberChef](https://gchq.github.io/CyberChef/)

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/stego_the_wisdom_of_knox/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/stego_the_wisdom_of_knox/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
