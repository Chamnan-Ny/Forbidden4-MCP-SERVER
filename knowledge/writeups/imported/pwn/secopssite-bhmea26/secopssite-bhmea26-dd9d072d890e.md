# Teto -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9F8270F70446C191`
> Repository: secopssite/BHMEA26
> Original path: pwn/teto.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/pwn/teto.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** insane

## Description

A terminal Tetris with all mitigations (PIE, canary, Full RELRO, NX). set_cell(x,y) accepts y=-1, writing into the width field; since the x bound is x < width, OR-ing bits into width grows the bound and turns the 1-bit write into an arbitrary OOB write (CSAW-2020 "blox" style). You leak via the board renderer, then hijack control-flow to a one_gadget.

## Concept

A terminal Tetris with all mitigations (PIE, canary, Full RELRO, NX). set_cell(x,y) accepts y=-1, writing into the width field; since the x bound is x < width, OR-ing bits into width grows the bound and turns the 1-bit write into an arbitrary OOB write (CSAW-2020 "blox" style). You leak via the board renderer, then hijack control-flow to a one_gadget.

## Objective

Reproduce the documented solution for Teto -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y gdb python3 python3-pip && pip3 install pwntools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 4. Run it

## Tools

python, pwntools, gdb, checksec, file

## Phases

### analysis: 4. Run it

solve.py needs its planner companions (exploit_agent.py, fast_full_planner.py, remote_loop.py, width14_fastbeam.py) and precomputed schedules (full_main_schedule_repaired.pkl, width14_final_5748.pkl) — beam-search planners over the deterministic srand(1) piece stream; not bundled here.

```bash
python3 solve.py LOCAL=1                                  # local test
python3 solve.py HOST= PORT= CONNECTIONS=12   # retries until ASLR aligns
# on success: REMOTE_PWNED, id, then the flag from cat /flag-*
```

## Source

- Repository: `secopssite/BHMEA26`
- Path: `pwn/teto.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/pwn/teto.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
