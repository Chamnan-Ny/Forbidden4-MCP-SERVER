# tw playing card

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BE92971CA73486B1`
> Repository: pwning/public-writeup
> Original path: twctf2018/tw_playing_card/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/tw_playing_card/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

We get a Nim binary that lets us play a small card game, with randomly generated cards and opponents.

## Concept

We get a Nim binary that lets us play a small card game, with randomly generated cards and opponents.

## Objective

Reproduce the documented solution for tw playing card and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Reversing shows that we have a check function at 0x4017B0 and a decrypt function at 0x410960. The check function looks at our randomly generated cards and checks that they are the following: If the check passes, then the decrypt function is run with the encrypted flag as the ciphertext and a textual representation of our cards as the key. We reversed the way the binary randomly generated our cards and found that it seeded its RNG with time(0). We then brute forced the time to use, but found that

Documented artifact:
2 of Spades
11 of Hearts
6 of Spades
4 of Hearts
9 of Diamonds

**Expected:** shows that we have a check function at 0x4017B0 and a decrypt function at 0x410960.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/tw_playing_card/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/tw_playing_card/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
