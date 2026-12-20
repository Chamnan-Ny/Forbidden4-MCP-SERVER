# iseewhatyoudidthere

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E3E6E01E7BD7213`
> Repository: pwning/public-writeup
> Original path: hackasat2020/iseewhatyoudidthere/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/iseewhatyoudidthere/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hackasat 2020
**Difficulty:** 

## Description

Your rival seems has been tracking satellites with a hobbiest antenna, and it's causing a lot of noise on my ground lines. Help me figure out what he's tracking so I can see what she's tracking This is similar to the Track the Sat challenge in a lot of ways. We are given TLEs for satellites. We are also given triplets of signals from a known station tracking known satellites and unknown station tracking unknown satellites.

## Concept

Your rival seems has been tracking satellites with a hobbiest antenna, and it's causing a lot of noise on my ground lines. Help me figure out what he's tracking so I can see what she's tracking This is similar to the Track the Sat challenge in a lot of ways. We are given TLEs for satellites. We are also given triplets of signals from a known station tracking known satellites and unknown station tracking unknown satellites.

## Objective

Reproduce the documented solution for iseewhatyoudidthere and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

The first step is to recover the azimuth and elevation data from the recovered signal. After plotting a couple signals and looking, we can see the PWM data is at exactly 50hz. Luckily there is 0 clock jitter, so this is pretty simple. The PWM pulses start precisely every 2048 samples, so we can just see when the falling edge occurs by looking for the next spike. Then we can recover the exact duty cycle by just taking the time of the falling edge and dividing by 2048. We do this every second, jus

## Source

- Repository: `pwning/public-writeup`
- Path: `hackasat2020/iseewhatyoudidthere/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/iseewhatyoudidthere/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
