---
id: challenge-pawn-pawn-bbc0d6
name: Pawn Pawn
description: So we have two files, notes.wav and secret.7z. When trying to extract secret.7z it asks for a password. So time to play the noets.wav file. Which turns out to be Morse code! Now a lot of people might have just done it by hand, but I tried and had a lot of mistakes. Why not use the tools availabe? Like this one! An online Morse audio decoder.
category: misc
triggers: [pawn pawn, general, unknown, pawn]
tools: [file]
artifacts: [.7z]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-neton-writeups-2021-443ae447abaa
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Pawn Pawn

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-443ae447abaa.json` (`TECH-9BF42CDDF0C1762B`)
**Source validation:** `imported`

## When to use

- Pawn Pawn
- general
- Unknown

## Steps

### 1. notes.wav

So we have two files, notes.wav and secret.7z. When trying to extract secret.7z it asks for a password. So time to play the noets.wav file. Which turns out to be Morse code! Now a lot of people might have just done it by hand, but I tried and had a lot of mistakes. Why not use the tools availabe? Like this one! An online Morse audio decoder. Documented artifact: 8/1P4P1/1PP3P1/1P1P2P1/1P2P1P1/1P3PP1/1P4P1/8 w - - 0 1 8/1PPPPP2/1P6/1P6/1PPPPP2/1P6/1PPPPP2/8 w - - 0 1 8/1PPPPPP1/1PPPPPP1/3PP3/3PP3/3PP3/3PP3/8 w - - 0 1 8/1PPPPPP1/1P4P1/1P4P1/1P4P1/1P4P1/1PPPPPP1/8 w - - 0 1 8/1P4P1/1PP3P1/1P1P2P1/1P2P1P1/1P3PP1/1P4P1/8 w - - 0 1 5P2/3PP3/3P4/3P4/2PP4/3P4/3PP3/5P2 w - - 0 1 { 8/1PPPPPP1/1P6/1P6/1P6/1P6/1PPPPPP1/8 w - - 0 1 C 8/1P4P1/1P4P1/1PPPPPP1/1P4P1/1P4P1/1P4P1/8 w - - 0 1 H 8/1PPPPPP1/1P6/1P6/1PPPPPP1/1P6/1PPPPPP1/8 w - - 0 1 E 8/1PPPPPP1/1P6/1P6/1P6/1P6/1PPPPPP1/8 w - - 0 1 C 8/1P2P3/1P1P4/1PP5/1P1P4/1P2P3/1P3P2/8 w - - 0 1 K 8/8/8/8/8/8/1PPPPPP1/8 w - - 0 1 _ 8/1P4P1/1PP2PP1/1P1PP1

**Expected:** THE ZI P P AS S W O R D I S 7 575 7 5 75

### 2. Chess!

So I ended up on wikipedia. I have seen the FEN notation on one of George Hotz's videos. So now to find an online interpreter for these. Like this one: So I got this after entering the first FEN line. Now to just do this over the whole file. Documented artifact: <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
