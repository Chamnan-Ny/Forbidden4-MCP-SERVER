# misc500 TNT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11839997F5340E64`
> Repository: pwning/public-writeup
> Original path: hitcon2016/misc500-TNT/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/misc500-TNT/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

This challenge is a service that accepts a string, uses the opsin library to check if it's a valid IUPAC organic chemical name (for example, the string 2,4,6-trinitrotoluene), and if so executes the string as x86 code.

## Concept

This challenge is a service that accepts a string, uses the opsin library to check if it's a valid IUPAC organic chemical name (for example, the string 2,4,6-trinitrotoluene), and if so executes the string as x86 code.

## Objective

Reproduce the documented solution for misc500 TNT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

The string is placed in RWX memory at 0x2468000; my solution was to come up with a payload (that was also a valid chemical name) that could output arbitrary bytes to 0x2469000. This way, when the payload was done running, it would fall through to my arbitrary bytes—which I chose to be connect-back shellcode. What kind of x86 instructions do we have available to us within a chemical name? The uppercase letters are all single-byte instructions that cover most of the inc/dec/push/pop a register ins

**Expected:** [RheNA-OXA-    5cbz -iodo-iodo-fmoc-iodo-fmoc-bara-cura-thia-fmoc-iodo-aza-PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   NEPTUNA-hect1ENE]
...
[ThiYl-OXA-    5cbz -soda-tms -oxa -tms -fmoc-keto-cbz -keto-osma-fmoc-tms PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   HECTANE]-    [PROPIO]-    [RheNA-OXA-    5cbz -iodo-iodo-fmoc-iodo-fmoc-bara-cura-thia-fmoc-iodo-aza-PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   NEPTUNA-hect1ENE]-   hECTENE-    [ThORA OXA-    5fmoc-fmoc-cera-ioda-rada-amyl-iodo-oxa-PHOSPha   PHOSPha   PHOSPha   NEPTUNA-hect1ENE]-   hECTENE-    [ThorA OXA-    5fmoc-arso-sila-cbz -thia-cbz -cbz -cbz -oxyl-tms -iodo-soda-cura-amyl-cbz -oxyl-oxyl-keto-osma-cbz -tms PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   NEPTUNA-hect1ENE]-   hECTENE-    [RheNA OXA-    5fmoc-tms -thia-amyl-bora-arsa-thia-fmoc-oxo PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   PHOSPha   NEPTUNA-hect1ENE]-   hECTENE-    [ThiyL OXA-    5fmoc-oxa -boc -oxyl-oxa -oxa -oxa -boc -o

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/misc500-TNT/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/misc500-TNT/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
