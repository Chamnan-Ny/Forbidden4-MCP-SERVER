# Pico CTF 2014 : The Valley Of Fear

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C70002C25629E2CA`
> Repository: ctfs/write-ups-2014
> Original path: pico-ctf-2014/crypto/the-valley-of-fear-20/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pico-ctf-2014/crypto/the-valley-of-fear-20/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Pico CTF 2014
**Difficulty:** 

## Description

The hint tells us that each of these three numbers might represent a word in a message. We are given 9 paragraphs in [book.txt]() with up to 17 lines for each sentence and quickly discover that each triple uses following scheme to encodes/hide a word: That means we get following words: The flag is Ceremonial plates.

## Concept

The hint tells us that each of these three numbers might represent a word in a message. We are given 9 paragraphs in [book.txt]() with up to 17 lines for each sentence and quickly discover that each triple uses following scheme to encodes/hide a word: That means we get following words: The flag is Ceremonial plates.

## Objective

Reproduce the documented solution for Pico CTF 2014 : The Valley Of Fear and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Phases

### analysis: Write-up

The hint tells us that each of these three numbers might represent a word in a message. We are given 9 paragraphs in [book.txt]() with up to 17 lines for each sentence and quickly discover that each triple uses following scheme to encodes/hide a word: That means we get following words: The flag is Ceremonial plates.

Documented artifact:
(1, 9, 4) === (paragraph, line-in-paragraph, word-in-line) === 4th word in 9th line of first paragraph

### analysis: Write-up (command 2)

The hint tells us that each of these three numbers might represent a word in a message. We are given 9 paragraphs in [book.txt]() with up to 17 lines for each sentence and quickly discover that each triple uses following scheme to encodes/hide a word: That means we get following words: The flag is Ceremonial plates.

Documented artifact:
(1,  9, 4) === the
(4,  2, 8) === flag
(4,  8, 3) === is
(7,  1, 5) === Ceremonial
(8, 10, 1) === plates

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `pico-ctf-2014/crypto/the-valley-of-fear-20/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pico-ctf-2014/crypto/the-valley-of-fear-20/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
