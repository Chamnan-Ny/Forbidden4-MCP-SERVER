# 33-moire

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D06129795815E2C`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: stego/33-moire.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/33-moire.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** 

## Description

moire.png — 40,980 B. A 1-bit PNG, 1024x768, of the pithead plate screened to a 4x4 ordered halftone. Carries all three decoys — none of them inside a works entry. screen-notes.txt — the process room's notes on the job. States the entire mechanism in the trade's own language, and never uses the word "bit." description.txt — story only, no hints. Labelled medium, built brutal: a 1-bit PNG has exactly one bitplane, and it *is* the picture, so there's no LSB to speak of. zsteg — which models bitplanes and channel orders — has nothing here to walk. This is the first stage where the standard kit does not apply at all.

## Concept

moire.png — 40,980 B. A 1-bit PNG, 1024x768, of the pithead plate screened to a 4x4 ordered halftone. Carries all three decoys — none of them inside a works entry. screen-notes.txt — the process room's notes on the job. States the entire mechanism in the trade's own language, and never uses the word "bit." description.txt — story only, no hints. Labelled medium, built brutal: a 1-bit PNG has exactly one bitplane, and it *is* the picture, so there's no LSB to speak of. zsteg — which models bitplanes and channel orders — has nothing here to walk. This is the first stage where the standard kit does not apply at all.

## Objective

Reproduce the documented solution for 33-moire and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- Solve

## Tools

python, strings, file, exiftool, zsteg

## Phases

### analysis: The mechanism

The plate is screened into 4x4 cells — 256 across by 192 down, 49,152 of them. A cell's ink weight k is its popcount (0 to 16), and that weight is always honoured: the picture is exactly the picture the photograph asked for. What's free is *which* pixels within a cell of weight k are inked. For weights 5 through 11, the pattern book contains three distinct arrangements of the same weight: a canonical pattern C_k used for non-carrier cells, and two more, A_k/B_k, encoding bit 0 and bit 1 for carr

Documented artifact:
k= 4  5,725 cells  1 arrangement     k= 9    790  2  5A5B 5A5E
k= 5  8,900 cells  2  141A 14A4      k=10  1,673  2  5B5E 5E5B
k= 6  7,787 cells  2  1A4A 2585      k=11  8,168  2  5BEB 5EBE
k= 7  5,692 cells  2  1A5A 25A5      k>=12 7,858  1 arrangement each
k= 8  2,559 cells  2  3C3C 5A5A

**Expected:** shows exactly two distinct arrangements at each carrying weight and exactly one everywhere else: The image hands you the alphabet for free.

### exploitation: Solve

solve.py opens only the shipped moire.png and takes the stage-32 flag as its key — no private build state, no RNG, no length hint from outside the payload itself. It rederives the pattern book from first principles (a pure function of the halftone's own clumping-energy ranking), requires every carrier cell to be one of its weight's two legal arrangements before emitting a bit (so a broken screen stops the solve rather than producing garbage), then prints the recovered flag and share.

```bash
python3 solve.py
```

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `stego/33-moire.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/stego/33-moire.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
