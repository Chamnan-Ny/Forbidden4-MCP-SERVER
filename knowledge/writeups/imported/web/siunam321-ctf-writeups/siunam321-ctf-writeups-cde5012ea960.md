# Beat me!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-00AA762AACE98C75`
> Repository: siunam321/CTF-Writeups
> Original path: PwnMe-2023-8-bits/Web/Beat-me/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Web/Beat-me/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** PwnMe 2023 8 Bits
**Difficulty:** 

## Description

101 solves / 50 points Difficulty: Medium Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Concept

101 solves / 50 points Difficulty: Medium Overall difficulty for me (From 1-10 stars): ★★★★★★☆☆☆☆

## Objective

Reproduce the documented solution for Beat me! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

burpsuite

## Phases

### exploitation: Exploitation

At this point, I'm trying to control the score, so that the hashing for loop statement will generate the correct signature. Now, we can set a breakpoint when the hashing statement's function is invoked: Then, gain some points and end the game: As expected, we hit the breakpoint. Next, I noticed that the _0x359a29 variable's value is 2, which is the current game state's score. Hmm... Can I access that variable in the "Console" tab during the breakpoint?? Wait, I can? I never seen this before!! Th

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `PwnMe-2023-8-bits/Web/Beat-me/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/PwnMe-2023-8-bits/Web/Beat-me/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
