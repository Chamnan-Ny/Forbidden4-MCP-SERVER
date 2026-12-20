# 12. Dyne doesn't like vinegar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2504E14B88756843`
> Repository: Cryptonite-MIT/LabyrinthCTF-2026
> Original path: 12_Dyne_doesn't_like_vinegar/README.md
> Source: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/12_Dyne_doesn't_like_vinegar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** LabyrinthCTF 2026
**Difficulty:** 

## Description

When you turn past the next corner, to your surprise you find a message though you cant possibly know from who. Could it possibly be from someone else who reached this point but could not find the way forward? Seems unlikely. The message is as follows: Ugw lkc jv cuvjc vme'n akukdtcz: <REDACTED_FLAG> Hxrn jw uapbgzn vgt ap lvfgznjtl wmbvjnm ld ljbqhdd mjl osnwh'u smdz idpow, fwptnctt nkk cgpy kdln kjdj mz gi jmn, kkob rdc fk elgjb?* Labyrinth was nice, someone called Dyne and his gang have been screening it, there's gonna be one show on 9/11 I think, I can't remember the name of a place south of the music hall where the show is gonna be. Probably the name of the town holds a way to find the secret. You might wanna look for the theme song of the 80's classic maybe that's the key to the secret.

## Concept

When you turn past the next corner, to your surprise you find a message though you cant possibly know from who. Could it possibly be from someone else who reached this point but could not find the way forward? Seems unlikely. The message is as follows: Ugw lkc jv cuvjc vme'n akukdtcz: <REDACTED_FLAG> Hxrn jw uapbgzn vgt ap lvfgznjtl wmbvjnm ld ljbqhdd mjl osnwh'u smdz idpow, fwptnctt nkk cgpy kdln kjdj mz gi jmn, kkob rdc fk elgjb?* Labyrinth was nice, someone called Dyne and his gang have been screening it, there's gonna be one show on 9/11 I think, I can't remember the name of a place south of the music hall where the show is gonna be. Probably the name of the town holds a way to find the secret. You might wanna look for the theme song of the 80's classic maybe that's the key to the secret.

## Objective

Reproduce the documented solution for 12. Dyne doesn't like vinegar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solve
- Solve (command 2)

## Tools

dcode

## Phases

### exploitation: Solve

The description mentions the movie _labyrinth_, and it being screened by someone called Dyne and his gang, here dyne is the name of one of the band members who've been performing for this, then the show at 9/11 was mentioned which was meant to be interpreted as 9th November 2026. Further if you look for the show at that exact date you'll find that it's happening in *Charleston Hall*, Charleston, South Carolina, USA, now the next part of the description mentioned that the name of the cipher is th

Documented artifact:
Ahh the it still isn't readable: <REDACTED_FLAG>

What is another way of ciphering similar to vinegar but doesn't like words, probably the show date will be of use, what was it again?

**Expected:** You might wanna look for the theme song of the 80's classic maybe that's the key to the secret.

### exploitation: Solve (command 2)

The description mentions the movie _labyrinth_, and it being screened by someone called Dyne and his gang, here dyne is the name of one of the band members who've been performing for this, then the show at 9/11 was mentioned which was meant to be interpreted as 9th November 2026. Further if you look for the show at that exact date you'll find that it's happening in *Charleston Hall*, Charleston, South Carolina, USA, now the next part of the description mentioned that the name of the cipher is th

Documented artifact:
<REDACTED_FLAG>

**Expected:** You might wanna look for the theme song of the 80's classic maybe that's the key to the secret.

## Source

- Repository: `Cryptonite-MIT/LabyrinthCTF-2026`
- Path: `12_Dyne_doesn't_like_vinegar/README.md`
- Commit: `0eb9e29e23806224cfb92a1fe439726b29a17ce6`
- URL: https://github.com/Cryptonite-MIT/LabyrinthCTF-2026/blob/0eb9e29e23806224cfb92a1fe439726b29a17ce6/12_Dyne_doesn't_like_vinegar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
