# BaseFFFF+1 (warmup, 1266 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-613D370F715856E1`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_huntress_ct/warmup_baseFFFF+1/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/warmup_baseFFFF+1/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2023 Huntress Ct
**Difficulty:** 

## Description

The file is a text file with 鹎驣𔔠𓁯噫谠啥鹭鵧啴陨驶𒄠陬驹啤鹷鵴𓈠𒁯ꔠ𐙡啹院驳啳驨驲挮售𖠰筆筆鸠啳樶栵愵欠樵樳昫鸠啳樶栵嘶谠ꍥ啬𐙡𔕹𖥡唬驨驲鸠啳𒁹𓁵鬠陬潧㸍㸍ꍦ鱡汻欱靡驣洸鬰渰汢饣汣根騸饤杦样椶𠌸. I tried Google Translate and it has a few words of Chinese but not the whole thing. Ran the ciphertext through cyberchef and dcode but got nothing. I thought the base64 hint would lead to another base code but none worked. I was overthinking this. The title is baseffff+1. ffff = 65535 + 1 = 65536. Convert from base65536 using Better Converter to get the flag.

## Concept

The file is a text file with 鹎驣𔔠𓁯噫谠啥鹭鵧啴陨驶𒄠陬驹啤鹷鵴𓈠𒁯ꔠ𐙡啹院驳啳驨驲挮售𖠰筆筆鸠啳樶栵愵欠樵樳昫鸠啳樶栵嘶谠ꍥ啬𐙡𔕹𖥡唬驨驲鸠啳𒁹𓁵鬠陬潧㸍㸍ꍦ鱡汻欱靡驣洸鬰渰汢饣汣根騸饤杦样椶𠌸. I tried Google Translate and it has a few words of Chinese but not the whole thing. Ran the ciphertext through cyberchef and dcode but got nothing. I thought the base64 hint would lead to another base code but none worked. I was overthinking this. The title is baseffff+1. ffff = 65535 + 1 = 65536. Convert from base65536 using Better Converter to get the flag.

## Objective

Reproduce the documented solution for BaseFFFF+1 (warmup, 1266 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, cyberchef, dcode

## Phases

### exploitation: Solution

The file is a text file with 鹎驣𔔠𓁯噫谠啥鹭鵧啴陨驶𒄠陬驹啤鹷鵴𓈠𒁯ꔠ𐙡啹院驳啳驨驲挮售𖠰筆筆鸠啳樶栵愵欠樵樳昫鸠啳樶栵嘶谠ꍥ啬𐙡𔕹𖥡唬驨驲鸠啳𒁹𓁵鬠陬潧㸍㸍ꍦ鱡汻欱靡驣洸鬰渰汢饣汣根騸饤杦样椶𠌸. I tried Google Translate and it has a few words of Chinese but not the whole thing. Ran the ciphertext through cyberchef and dcode but got nothing. I thought the base64 hint would lead to another base code but none worked. I was overthinking this. The title is baseffff+1. ffff = 65535 + 1 = 65536. Convert from base65536 using Better Converter to get the flag.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_huntress_ct/warmup_baseFFFF+1/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_huntress_ct/warmup_baseFFFF+1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
