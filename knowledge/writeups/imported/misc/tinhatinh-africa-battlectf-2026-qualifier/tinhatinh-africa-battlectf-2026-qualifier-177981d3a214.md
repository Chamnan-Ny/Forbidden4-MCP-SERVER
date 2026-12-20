# OT#007 — Centrifuge-Resonance: outrunning a working vibration interlock with one coil

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AAC919296D5EEFC`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: OT007.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/OT007.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

OT#007 — 140 points. A centrifuge cascade controller — two rotors, one vibration interlock — on a real Modbus/TCP endpoint. No source, no binary, no register map. Objective: physically destroy the cascade by driving vibration past the destructive threshold, then read the incident flag the controller records. Unlike the other OT challenges here, the protection works: vibration forces a controlled stop and the trip latches.

## Concept

FC1/3/4/5/6/15/16 answer; FC2 is not implemented — the server closes the TCP connection instead of faulting, so any FC2 sweep silently loses its socket. FC6 ACKs every address 0..99 while only HR0..HR4 retain data, so the setpoints only showed up under FC16. Probing gives coils 0..7, registers 0..99; the unit id is ignored. A second socket reads all zeros: state lives on the connection, so the attack fits in one.

## Objective

Reproduce the documented solution for OT#007 — Centrifuge-Resonance: outrunning a working vibration interlock with one coil and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Trip, latch, override
- Result

## Tools

python

## Phases

### analysis: Trip, latch, override

Power only (0x01) at B=3000, then the B=6000 latch test, tuples (IR0, IR2, IR3, IR4) = state, rotor A, rotor B, vibration: The last still-running sample was vib 148 and the following poll already showed the stop, so the trip set point sits just above 148 — with ~1 s polls on a ramp of roughly 35 levels/s that is a (148, 185] bracket, and we never needed it tighter than that. The B=4000 sweep agrees: it tripped after sampled peaks of 124-131.

**Expected:** state=1 B=1897 vib=98    state=1 B=2594 vib=134   state=1 B=2850 vib=148
state=3 B=788  vib=40    state=3 B=112  vib=5     state=3 B=15   vib=0
latched state now: (3, 0, 216, 11)   power cycle coil0: (3, 0, 113, 5)   coils(0x01): (3, 0, 11, 0)
pulse coil1: state 3 -> 3 (on) -> 3 (off)
pulse coil2: state 3 -> 1 (on) -> 1 (off)   >>> coil2 CLEARS THE TRIP LATCH

### analysis: Result

4.8 s from the two writes to IR0 = 4 in the final run, with no trip sample in between; the flag was reproduced four independent times, the first with the fatter form (coils 0xFF, setpoint 10000) that rode the 6095 cap at IR4 316.

**Expected:** [t+ 1.2s] IR0=1 A=0 B=3794 vib=197
[t+ 2.4s] IR0=1 A=0 B=5188 vib=269
[t+ 3.6s] IR0=1 A=0 B=5701 vib=296
[t+ 4.8s] IR0=4 A=0 B=5786 vib=300
FLAG: <REDACTED_FLAG>

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `OT007.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/OT007.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
