# Mega Sonk in MegaRust

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-13984741DB4AF284`
> Repository: google/google-ctf
> Original path: 2025/quals/misc-mega-rust-1/attachments/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/misc-mega-rust-1/attachments/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2025
**Difficulty:** 

## Description

Compilation toolchain based on https://github.com/ricky26/rust-mega-drive https://github.com/rust-lang/rustc_codegen_gcc Graphics credits: https://opengameart.org/content/8-color-full-game-sprite-tiles https://opengameart.org/content/plastic-shamtastic https://opengameart.org/content/wasp-0

## Concept

Compilation toolchain based on https://github.com/ricky26/rust-mega-drive https://github.com/rust-lang/rustc_codegen_gcc Graphics credits: https://opengameart.org/content/8-color-full-game-sprite-tiles https://opengameart.org/content/plastic-shamtastic https://opengameart.org/content/wasp-0

## Objective

Reproduce the documented solution for Mega Sonk in MegaRust and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** mame genesis -cart sonk.md

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** mame genesis -cart sonk.md -record solution.inp
python3 submit.py /home/user/.mame/inp/solution.inp mega.2025.ctfcompetition.com 1337

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
make sonk.md
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
make run
```

## Source

- Repository: `google/google-ctf`
- Path: `2025/quals/misc-mega-rust-1/attachments/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/misc-mega-rust-1/attachments/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
