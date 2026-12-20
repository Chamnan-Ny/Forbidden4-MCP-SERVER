# TWGC — Pwnable Problem — Writeup by Corwin de Boor (@strikeskids)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-22FCF74CA3CD3C90`
> Repository: pwning/public-writeup
> Original path: twctf2018/twgc/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/twgc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

A choice-action style problem where you can create and update "variables". You can also add a reference from one variable to another. In order to resolve these references, we have a garbage collector.

## Concept

A choice-action style problem where you can create and update "variables". You can also add a reference from one variable to another. In order to resolve these references, we have a garbage collector.

## Objective

Reproduce the documented solution for TWGC — Pwnable Problem — Writeup by Corwin de Boor (@strikeskids) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

There were a few unintentional bugs in this problem that were not exploitable. However, there is a clear intentional bug in the garbage collector. When an object is promoted to the major heap, its references are not recursively moved. We create an object, force 15 minor collection by allocating, add some children to our original object, and force another minor collection. This causes the children of our original object to be collected but leaves their pointers intact. We get a heap leak by overl

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/twgc/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/twgc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
