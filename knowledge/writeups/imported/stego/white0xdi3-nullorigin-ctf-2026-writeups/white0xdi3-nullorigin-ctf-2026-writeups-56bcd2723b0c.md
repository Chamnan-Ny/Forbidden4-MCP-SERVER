# 32-safelight

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A69EFC2B482932AF`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/32-safelight.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/32-safelight.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

print.png — 319,407 B. 8-bit grayscale, 900x620, the pithead plate clamped into the range [3, 250]. Carries two tEXt chunks and one decoy in its bitplane 0. negative.png — 321,592 B. 8-bit grayscale, 900x620, no metadata at all. It's *almost* exactly 255 - print. keycard.txt — the operator's card. It publishes the chain's key schedule, and that's this stage's real cargo. description.txt — story only, no hints.

## Concept

print.png — 319,407 B. 8-bit grayscale, 900x620, the pithead plate clamped into the range [3, 250]. Carries two tEXt chunks and one decoy in its bitplane 0. negative.png — 321,592 B. 8-bit grayscale, 900x620, no metadata at all. It's *almost* exactly 255 - print. keycard.txt — the operator's card. It publishes the chain's key schedule, and that's this stage's real cargo. description.txt — story only, no hints.

## Objective

Reproduce the documented solution for 32-safelight and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- Solve

## Tools

python, file, exiftool

## Phases

### analysis: The mechanism

Neither image hides anything on its own. The channel exists only in the disagreement between them — a player working one file at a time can work forever. An honest negative gives r == 0 everywhere. Over the shipped pair, r takes four values, and their magnitudes are the entire puzzle: The 560 carrier pixels are drawn from every pixel the decoy glyph doesn't occupy, so the two classes never collide, and they're read row-major. 560 bits is 70 bytes — the works entry taught by stage 31, XORed with

Documented artifact:
r = print + negative - 255

### exploitation: Solve

solve.py runs from the two shipped PNGs and the stage-31 flag, nothing else. It confirms the residual alphabet sits within {-1, 0, 1, 3}, that no decoy pixel is also a data pixel, that the recovered bit count divides evenly by 8, then prints the recovered flag and share. It also checks the traps mechanically: confirms the real flag is absent from bitplane 0, and prints the tEXt decoy as found.

```bash
python3 solve.py
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/32-safelight.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/32-safelight.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
