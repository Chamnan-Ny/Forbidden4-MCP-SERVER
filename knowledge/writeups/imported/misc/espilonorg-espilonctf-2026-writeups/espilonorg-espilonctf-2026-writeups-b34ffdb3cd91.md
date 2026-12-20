# Wired Airwave 013 -- Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A36E392D59FFF97`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Wired_Airwave_013/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Wired_Airwave_013/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge exposes: tcp/9001: raw interleaved int8 IQ stream (2-FSK bursts) tcp/31337: maintenance console Goal: 1. Demodulate valid RF frames from IQ. 2. Recover the maintenance token hidden in maintenance frames. 3. Submit it with unlock on the console.

## Concept

The challenge exposes: tcp/9001: raw interleaved int8 IQ stream (2-FSK bursts) tcp/31337: maintenance console Goal: 1. Demodulate valid RF frames from IQ. 2. Recover the maintenance token hidden in maintenance frames. 3. Submit it with unlock on the console.

## Objective

Reproduce the documented solution for Wired Airwave 013 -- Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Unlock

## Tools

netcat, python

## Phases

### analysis: Unlock

Server returns the flag.

```bash
nc  31337
unlock 0BS3RV3-L41N-868
```

**Expected:** returns the flag.

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Wired_Airwave_013/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Wired_Airwave_013/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
