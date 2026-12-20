# crypto320 wob key

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF5E3CA27F55249C`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/crypto320-wob-key/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/crypto320-wob-key/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

My friend won't believe that I signed it, and is now challenging me to sign anything she throws at me! Can you beat it? Find it at wob-key-e1g2l93c.9447.plumbing port 9447

## Concept

My friend won't believe that I signed it, and is now challenging me to sign anything she throws at me! Can you beat it? Find it at wob-key-e1g2l93c.9447.plumbing port 9447

## Objective

Reproduce the documented solution for crypto320 wob key and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

wob-key and wob-key-hard are very similar challenges. In both challenges, you are asked to sign 17 random 128-byte messages using the signing algorithm from crypto130-dub-key. Unlike in dub-key, however, you do not know what to sign in advance. The only difference is that wob-key lets you sign 65536 messages before trying to solve the challenge, while wob-key-hard only lets you have 350 messages. Since we want to get both, we'll just focus on doing it in less than 350 messages. Because you need

**Expected:** the result is the product of the chain lengths.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/crypto320-wob-key/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/crypto320-wob-key/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
