# BabyEncoder challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-87C8066BEF5CA386`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-09-17-0CTF/babyencoder/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-09-17-0CTF/babyencoder/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2022 09 17 0 CTF
**Difficulty:** 

## Description

The reverse engineering part was simple enough I don't think there's anything noteworthy to be said about it. I have manually cleaned the double operations up, and fixed the buffer sizes in the entrypoint a bit. The decompiled source is available in chal.cpp. It might not be bit compatible with the official challenge due to the float cleanup but it does not matter for this solution.

## Concept

The reverse engineering part was simple enough I don't think there's anything noteworthy to be said about it. I have manually cleaned the double operations up, and fixed the buffer sizes in the entrypoint a bit. The decompiled source is available in chal.cpp. It might not be bit compatible with the official challenge due to the float cleanup but it does not matter for this solution.

## Objective

Reproduce the documented solution for BabyEncoder challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

If you average every values in the arrays [i::16] for i in range(16) then you get a nice cosin funtion you can graph and then you can fit it with the function scale * cos(x + x0) + offset using optimize.curve_fit. This always works nicely and almost always gives the correct scale and offset for the 8th byte. The value of the 8th byte is simply scale and the o8 parameter is x0. Then I thought it’d be nice if it worked for 7th byte and it didn’t (probably because you can't just group together valu

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-09-17-0CTF/babyencoder/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-09-17-0CTF/babyencoder/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
