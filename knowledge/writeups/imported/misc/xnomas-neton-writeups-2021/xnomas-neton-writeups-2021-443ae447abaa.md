# Pawn Pawn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BF42CDDF0C1762B`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: PawnPawn/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/PawnPawn/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

So we have two files, notes.wav and secret.7z. When trying to extract secret.7z it asks for a password. So time to play the noets.wav file. Which turns out to be Morse code! Now a lot of people might have just done it by hand, but I tried and had a lot of mistakes. Why not use the tools availabe? Like this one! An online Morse audio decoder.

## Concept

So we have two files, notes.wav and secret.7z. When trying to extract secret.7z it asks for a password. So time to play the noets.wav file. Which turns out to be Morse code! Now a lot of people might have just done it by hand, but I tried and had a lot of mistakes. Why not use the tools availabe? Like this one! An online Morse audio decoder.

## Objective

Reproduce the documented solution for Pawn Pawn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- notes.wav
- Chess!

## Tools

file

## Phases

### analysis: notes.wav

So we have two files, notes.wav and secret.7z. When trying to extract secret.7z it asks for a password. So time to play the noets.wav file. Which turns out to be Morse code! Now a lot of people might have just done it by hand, but I tried and had a lot of mistakes. Why not use the tools availabe? Like this one! An online Morse audio decoder.

Documented artifact:
8/1P4P1/1PP3P1/1P1P2P1/1P2P1P1/1P3PP1/1P4P1/8 w - - 0 1
8/1PPPPP2/1P6/1P6/1PPPPP2/1P6/1PPPPP2/8 w - - 0 1
8/1PPPPPP1/1PPPPPP1/3PP3/3PP3/3PP3/3PP3/8 w - - 0 1
8/1PPPPPP1/1P4P1/1P4P1/1P4P1/1P4P1/1PPPPPP1/8 w - - 0 1
8/1P4P1/1PP3P1/1P1P2P1/1P2P1P1/1P3PP1/1P4P1/8 w - - 0 1
5P2/3PP3/3P4/3P4/2PP4/3P4/3PP3/5P2 w - - 0 1 {
8/1PPPPPP1/1P6/1P6/1P6/1P6/1PPPPPP1/8 w - - 0 1 C
8/1P4P1/1P4P1/1PPPPPP1/1P4P1/1P4P1/1P4P1/8 w - - 0 1 H
8/1PPPPPP1/1P6/1P6/1PPPPPP1/1P6/1PPPPPP1/8 w - - 0 1 E
8/1PPPPPP1/1P6/1P6/1P6/1P6/1PPPPPP1/8 w - - 0 1 C
8/1P2P3/1P1P4/1PP5/1P1P4/1P2P3/1P3P2/8 w - - 0 1 K
8/8/8/8/8/8/1PPPPPP1/8 w - - 0 1 _
8/1P4P1/1PP2PP1/1P1PP1P1/1P1PP1P1/1P4P1/1P4P1/8 w - - 0 1 M
8/3PP3/2P2P2/1P4P1/1PPPPPP1/1P4P1/1P4P1/8 w - - 0 1 A
8/1PPPPPP1/1PPPPPP1/3PP3/3PP3/3PP3/3PP3/8 w - - 0 1 T
8/1PPPPP2/1P6/1P6/1PPPPP2/1P6/1PPPPP2/8 w - - 0 1 E
3P4/4PP2/5P2/5P2/5PP1/5P2/4PP2/3P4 w - - 0 1 }

**Expected:** THE ZI P P AS S W O R D I S 7 575 7 5 75

### analysis: Chess!

So I ended up on wikipedia. I have seen the FEN notation on one of George Hotz's videos. So now to find an online interpreter for these. Like this one: So I got this after entering the first FEN line. Now to just do this over the whole file.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `PawnPawn/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/PawnPawn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
