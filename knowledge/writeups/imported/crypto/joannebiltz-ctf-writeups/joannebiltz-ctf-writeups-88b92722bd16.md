# Refill on Soup (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68A83907D760C856`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_deadface_ctf/crypto_refill_on_soup/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/crypto_refill_on_soup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2023 Deadface CTF
**Difficulty:** 

## Description

How could we have missed this?? There were TWO word searches stuck together that the DEADFACE courier dropped. We’ve already solved the first one, but maybe solving this second word search will help us uncover the secret message they’re trying to covertly relay to the other members of DEADFACE. Hopefully, THIS will tell us how they plan to execute their next move. Submit the flag as <REDACTED_FLAG> (e.g., <REDACTED_FLAG>) You are given a word search puzzle to solve

## Concept

How could we have missed this?? There were TWO word searches stuck together that the DEADFACE courier dropped. We’ve already solved the first one, but maybe solving this second word search will help us uncover the secret message they’re trying to covertly relay to the other members of DEADFACE. Hopefully, THIS will tell us how they plan to execute their next move. Submit the flag as <REDACTED_FLAG> (e.g., <REDACTED_FLAG>) You are given a word search puzzle to solve

## Objective

Reproduce the documented solution for Refill on Soup (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

dcode

## Phases

### exploitation: Solution

Solve the word search and you get the leftover letters: . NVAVAOLSHZASP UL MVYAOLMS HNHUZDLY AOHANVL ZPUZPKL AOLIYHJ RLAZZAVW NQWKDDEV WZLZTJNTH XSKEADVUC BVTR KLHSW EEBGBDTH HZAOLFMSFHJYVZZ Use Vignere cipher to decode text: GOTOTHELASTLI NE FORTHEFL AGANSWER THATGOE SINSIDE THEBRAC KETSSTOP GJPDWWXO PSESMCGMA QLDXTWONV UOMK DEALP XXUZUWMA ASTHEYFLYACROSS Reformatted GOTO THE LAST LINE FOR THE FLAG ANSWER THAT GOES INSIDE THE BRACKETS STOP ASTHEYFLYACROSS

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_deadface_ctf/crypto_refill_on_soup/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_deadface_ctf/crypto_refill_on_soup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
