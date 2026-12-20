# Dig your ears

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9852A50E69F1BD11`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/misc/Dig your ears/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/Dig%20your%20ears/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Hash of wave file: 984f78ffff6f65ddab6e93d7cac5694b1ce33ed65a6ed8c0918d2b2fbfcf00be Identify that there is a recurring pattern every 10 millisecond. Slice the wave file into 10 milliseconds chunks. On each chunk, perform Fast Fourier Transform to extract the dominant frequency. If the frequency is 1200Hz, it is a 0 bit, if it is 2400Hz, it is 1 bit. These bits combines to form the flag data. Convert flag data from binary to ascii to get the flag.

## Concept

Hash of wave file: 984f78ffff6f65ddab6e93d7cac5694b1ce33ed65a6ed8c0918d2b2fbfcf00be Identify that there is a recurring pattern every 10 millisecond. Slice the wave file into 10 milliseconds chunks. On each chunk, perform Fast Fourier Transform to extract the dominant frequency. If the frequency is 1200Hz, it is a 0 bit, if it is 2400Hz, it is 1 bit. These bits combines to form the flag data. Convert flag data from binary to ascii to get the flag.

## Objective

Reproduce the documented solution for Dig your ears and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, dig

## Phases

### exploitation: Solution

Hash of wave file: 984f78ffff6f65ddab6e93d7cac5694b1ce33ed65a6ed8c0918d2b2fbfcf00be Identify that there is a recurring pattern every 10 millisecond. Slice the wave file into 10 milliseconds chunks. On each chunk, perform Fast Fourier Transform to extract the dominant frequency. If the frequency is 1200Hz, it is a 0 bit, if it is 2400Hz, it is 1 bit. These bits combines to form the flag data. Convert flag data from binary to ascii to get the flag.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/misc/Dig your ears/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/Dig%20your%20ears/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
