# trackthesat

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A858D90C6873220`
> Repository: pwning/public-writeup
> Original path: hackasat2020/trackthesat/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/trackthesat/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hackasat 2020
**Difficulty:** 

## Description

You're in charge of controlling our hobbiest antenna. The antenna is controlled by two servos, one for azimuth and the other for elevation. Included is an example file from a previous control pattern. Track the satellite requested so we can see what it is broadcasting We are given a file containing a README with info about controlling the servos: they take in numbers between 2457 and 7372 for 0 to 180 degrees of rotation. We are also given a file with TLEs for several satellites. Finally a few examples are given that allow one to test their solution.

## Concept

You're in charge of controlling our hobbiest antenna. The antenna is controlled by two servos, one for azimuth and the other for elevation. Included is an example file from a previous control pattern. Track the satellite requested so we can see what it is broadcasting We are given a file containing a README with info about controlling the servos: they take in numbers between 2457 and 7372 for 0 to 180 degrees of rotation. We are also given a file with TLEs for several satellites. Finally a few examples are given that allow one to test their solution.

## Objective

Reproduce the documented solution for trackthesat and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

This problem is a pretty trivial application of orbital tracking. We just need to find azimuth and elevation for a point on Earth to a satellite which most software packages easily handle. After that, we can just scale those numbers based on the provided PWM scale.

## Source

- Repository: `pwning/public-writeup`
- Path: `hackasat2020/trackthesat/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/trackthesat/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
