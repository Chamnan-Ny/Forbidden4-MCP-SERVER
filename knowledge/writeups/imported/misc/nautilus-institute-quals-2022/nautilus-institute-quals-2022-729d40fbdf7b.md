# ncuts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0A01CF4074D2516`
> Repository: Nautilus-Institute/quals-2022
> Original path: ncuts/README.md
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/ncuts/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

Public quals 2022 write-up for ncuts.

## Concept

Reproduce the documented solution for ncuts and recover the flag.

## Objective

Reproduce the documented solution for ncuts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

curl, python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** A (binary?) ninja broke the flag into many pieces.
Can you reassemble them?

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
curl -fsSL https://crystal-lang.org/install.sh | sudo bash
sudo apt install build-essential \
    gcc-aarch64-linux-gnu \
    gcc-alpha-linux-gnu \
    gcc-powerpc-linux-gnu \
    gcc-hppa-linux-gnu \
    gcc-arm-linux-gnueabi \
    gcc-s390x-linux-gnu \
    gcc-mipsel-linux-gnu \
    gcc-powerpc64-linux-gnu \
    gcc-sparc64-linux-gnu \
    gcc-riscv64-linux-gnu \
    gcc-mips64-linux-gnuabi64 \
    gcc-sh4-linux-gnu \
    gcc-m68k-linux-gnu \
    g++-multilib \
    gcc-mingw-w64 \
    wine64 \
    python3-pip
pip3 install progressbar2
```

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `ncuts/README.md`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/ncuts/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
