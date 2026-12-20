# 3in1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1C70DDFA1D25A62`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: pwn/3in1/challenge/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/pwn/3in1/challenge/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Base image: Source refs: Challenge patches:

## Concept

Base image: Source refs: Challenge patches:

## Objective

Reproduce the documented solution for 3in1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ubuntu:26.04@sha256:53958ec7b67c2c9355df922dd08dbf0360611f8c3cdb656875e81873db9ffdba

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Linux:    https://github.com/gregkh/linux.git @ fdb6fcb41cc741ad5eaa7995f278dfcb94fdf795
QEMU:     https://github.com/qemu/qemu.git @ b83371668192a705b878e909c5ae9c1233cbd5fb
Ladybird: https://github.com/LadybirdBrowser/ladybird.git @ 53a956c68c034bda97035c9edaf39c1cabad96ff

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** patches/qemu_1.patch
patches/qemu_2.patch
patches/ladybird_1.patch

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `pwn/3in1/challenge/README.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/pwn/3in1/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
