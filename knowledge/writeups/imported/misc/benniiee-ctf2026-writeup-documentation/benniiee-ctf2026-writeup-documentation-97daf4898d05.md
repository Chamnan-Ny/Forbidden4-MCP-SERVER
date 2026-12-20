# Cards are for Nerds

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CDB61293BA85030`
> Repository: benniiee/ctf2026-writeup-documentation
> Original path: medium-challenge/Cards are for Nerds/writeup.md
> Source: https://github.com/benniiee/ctf2026-writeup-documentation/blob/c5d88900f52090e46a5cf6099167c8a16d34ca78/medium-challenge/Cards%20are%20for%20Nerds/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge gives us a ZIP file containing 10 cropped screenshots of Magic: The Gathering cards. Some of the crops show a full card, while others only show artwork, flavor text, rules text, or the bottom part of the card. The goal is to identify all 10 cards using Scryfall, take the first letter of each card's English name in order from 01 to 10, and combine the letters into the flag. The useful information is already inside the images. Each crop has a clue, such as flavor text, rules text, a type line, an artist name, a set code, a collector number, or the artwork itself. Scryfall was useful for searching these details, while Google Image Search helped when I needed to identify artwork or recognize which crossover set the card came from. My plan was: Look at each image and write down every readable clue Search for the exact card on Scryfall Use advanced filters when the normal search

## Concept

This challenge gives us a ZIP file containing 10 cropped screenshots of Magic: The Gathering cards. Some of the crops show a full card, while others only show artwork, flavor text, rules text, or the bottom part of the card. The goal is to identify all 10 cards using Scryfall, take the first letter of each card's English name in order from 01 to 10, and combine the letters into the flag. The useful information is already inside the images. Each crop has a clue, such as flavor text, rules text, a type line, an artist name, a set code, a collector number, or the artwork itself. Scryfall was useful for searching these details, while Google Image Search helped when I needed to identify artwork or recognize which crossover set the card came from. My plan was: Look at each image and write down every readable clue Search for the exact card on Scryfall Use advanced filters when the normal search

## Objective

Reproduce the documented solution for Cards are for Nerds and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Image 01 — Indicate
- Image 03 — Opt
- Image 04 — Vampiric Tutor
- Image 06 — Counterspell

## Tools

file

## Phases

### analysis: Image 01 — Indicate

The first image showed the flavor text "You." — Sorin Markov. I searched for the quote and the character name using Scryfall's flavor-text filter: This led to Indicate, which gives the letter I.

**Expected:** ft:"Sorin Markov"

### analysis: Image 03 — Opt

The image contained flavor text referring to Captain Storm. I searched for the phrase using Scryfall's flavor-text filter: This identified the card as Opt, giving the letter O.

**Expected:** ft:"Captain Storm"

### analysis: Image 04 — Vampiric Tutor

This crop only showed the bottom part of the card. The readable details were: Set code: DMR Collector number: 108 Artist: Raymond Swanland Searching by set and collector number narrowed it down to Vampiric Tutor, giving the letter V.

**Expected:** set:dmr cn:108

### analysis: Image 06 — Counterspell

The card text says "Counter target spell." The bottom of the card also showed the set code DSC, collector number 114, and artist Zack Stella. Searching by the set and collector number gave Counterspell, giving the letter C.

**Expected:** set:dsc cn:114

### analysis: Image 07 — Arcane Signet

This image showed a blood-stained crate with a handprint and partial lettering. The visible text was enough to search within the Star Trek Commander set, and the artwork matched Arcane Signet. The card gives the letter A.

**Expected:** set:trc name:/^a/

### analysis: Image 08 — Rampant Growth

This image showed several people in purple clothing standing above a futuristic settlement. The green card frame and the Star Trek Commander artwork helped narrow the result down. I searched the set for green cards beginning with R and compared the artwork: The card was Rampant Growth, giving the letter R.

**Expected:** set:trc name:/^r/ c:g

### analysis: Image 09 — Dark Ritual

The artwork showed Doctor Doom and the rules text contained "Add {B}{B}{B}." Searching the rules text and checking the Marvel crossover print identified Dark Ritual. This gives the letter D.

**Expected:** o:"Add {B}{B}{B}"

### analysis: Image 10 — Swords to Plowshares

The last image showed an older man walking through a garden or field. The artwork matched the Star Trek Commander card Swords to Plowshares. This gives the letter S.

**Expected:** set:trc name:/^s/

### analysis: Result

After identifying all 10 cards and taking the first letter of each card name in order, the letters spelled ILOVECARDS. The flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `benniiee/ctf2026-writeup-documentation`
- Path: `medium-challenge/Cards are for Nerds/writeup.md`
- Commit: `c5d88900f52090e46a5cf6099167c8a16d34ca78`
- URL: https://github.com/benniiee/ctf2026-writeup-documentation/blob/c5d88900f52090e46a5cf6099167c8a16d34ca78/medium-challenge/Cards%20are%20for%20Nerds/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
