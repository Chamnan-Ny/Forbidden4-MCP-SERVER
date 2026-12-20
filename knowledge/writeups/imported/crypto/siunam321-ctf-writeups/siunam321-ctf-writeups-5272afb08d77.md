# Chandi Bot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E797B2068037E562`
> Repository: siunam321/CTF-Writeups
> Original path: RITSEC-CTF-2023/Chandi-Bot/Chandi-Bot-1-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Chandi-Bot/Chandi-Bot-1-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** RITSEC CTF 2023
**Difficulty:** 

## Description

1. Chandi Bot 1 2. Chandi Bot 2 3. Chandi Bot 3 4. Chandi Bot 4 5. Chandi Bot 5 6. Chandi Bot 6

## Concept

1. Chandi Bot 1 2. Chandi Bot 2 3. Chandi Bot 3 4. Chandi Bot 4 5. Chandi Bot 5 6. Chandi Bot 6

## Objective

Reproduce the documented solution for Chandi Bot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag

## Tools

wget, file, zsteg, git, dig

## Phases

### flag_recovery: Find the flag

In this challenge, we need 3 commands: */balance to check how many point we have, /rps to play "Rock Paper Scissors" to gain points, /dad to gain 1 point, /buy-flag to buy flag for 10000 points* First, let's check our balance: We got 0 point. Then, gain 1 point by using /dad command: Next, use /rps to play "Rock Paper Scissors": Hmm... we can't wager 0 points... I wonder can we go negative points: Ohh!! We can! And we gain 1 point!! Let's use that logic vulnerbility to gain 9999999 points!! Boom

```bash
/rps choice:Rock wager:-9999999
```

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `RITSEC-CTF-2023/Chandi-Bot/Chandi-Bot-1-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/RITSEC-CTF-2023/Chandi-Bot/Chandi-Bot-1-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
