# nlinks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-162C3ED123071E7C`
> Repository: Nautilus-Institute/quals-2023
> Original path: nlinks/README.md
> Source: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/nlinks/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2023
**Difficulty:** 

## Description

This challenge has two flags. The sequence of the first N binaries is known (in their file names). The first flag only requires the recovery of the first M bytes out of the first N binaries. The second flag requires a full recovery of all involved bytes.

## Concept

This challenge has two flags. The sequence of the first N binaries is known (in their file names). The first flag only requires the recovery of the first M bytes out of the first N binaries. The second flag requires a full recovery of all involved bytes.

## Objective

Reproduce the documented solution for nlinks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** A (binary?) ninja cut the rope of flag into many pieces.
Can you relink the rope and retrieve the flag?

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
sudo apt install build-essential \
    g++ \
    python3-pip
pip3 install rich networkx numba jinja2
```

## Source

- Repository: `Nautilus-Institute/quals-2023`
- Path: `nlinks/README.md`
- Commit: `9d37e8d0aea3762d76c8b4ca36fce108627ce492`
- URL: https://github.com/Nautilus-Institute/quals-2023/blob/9d37e8d0aea3762d76c8b4ca36fce108627ce492/nlinks/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
