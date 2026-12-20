# crypto130 dub key

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EEEB6C4F6A71CBC`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/crypto130-dub-key/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/crypto130-dub-key/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

My friend set up a small signing scheme, however she won't let me sign stuff. Can you get it signed? Find it at dub-key-t8xd5pn6.9447.plumbing port 9447

## Concept

My friend set up a small signing scheme, however she won't let me sign stuff. Can you get it signed? Find it at dub-key-t8xd5pn6.9447.plumbing port 9447

## Objective

Reproduce the documented solution for crypto130 dub key and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

radare2

## Phases

### exploitation: Solution

The signing algorithm is a bit of a curious one. It signs 128-byte messages as follows: prepend a 128-byte secret to get a 256-byte buffer treat the 256-byte buffer as a directed graph, with each edge being i→buf[i] for each i from 0 to 255, calculate the "chain length" starting at node i (the number of nodes you can visit before you reach a previously-visited node) the result is the product of the chain lengths. In this challenge, you need to generate the signature for a specific 128-byte messa

**Expected:** the result is the product of the chain lengths.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/crypto130-dub-key/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/crypto130-dub-key/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
