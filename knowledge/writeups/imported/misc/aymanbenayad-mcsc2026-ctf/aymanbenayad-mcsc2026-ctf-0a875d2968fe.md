# impossible

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B5FAA6CC6FA5F94A`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: Blockchain/impossible/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/Blockchain/impossible/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "Have you heard of the impossible game, now available in the blockchain!" The file wallet.txt and src.zip were provided.

## Concept

Description: "Have you heard of the impossible game, now available in the blockchain!" The file wallet.txt and src.zip were provided.

## Objective

Reproduce the documented solution for impossible and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

file

## Phases

### analysis: Writeup

Trying to solve this challenge as every smart contract challenge isn't logical, every player have the same wallet and the same blockchain instance, so if one player win; all the players win, which is impossible. In the win condition it's said that if a player win, reveal secret with middleware, secret is a private variable in GameStorage.sol: bytes32 private secret;, even if it's private you can directly read it since it's in the blockchain with cast storage 0xB7A5bd0345EF1Cc5E66bf61BdeC17D2461f

```java
function isSolved() public view returns (bool) {
        // if a player win, reveal secret with middleware
        return game.won();
    }
```

**Expected:** reveal secret with middleware, secret is a private variable in GameStorage.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `Blockchain/impossible/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/Blockchain/impossible/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
