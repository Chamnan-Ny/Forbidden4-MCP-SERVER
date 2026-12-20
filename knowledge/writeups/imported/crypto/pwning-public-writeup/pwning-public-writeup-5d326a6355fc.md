# crypto150 hackpad

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51D8F41A571D758A`
> Repository: pwning/public-writeup
> Original path: hitcon2016/crypto150-hackpad/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/crypto150-hackpad/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `padding_oracle`
**Platform:** Hitcon 2016
**Difficulty:** 

## Description

My site was hacked. The secret was leaked. (link to pcap)

## Concept

My site was hacked. The secret was leaked. (link to pcap)

## Objective

Reproduce the documented solution for crypto150 hackpad and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Phases

### analysis: Writeup

Browsing the given pcap, we see encrypted ciphertext, and a bunch of calls to a web service that decrypts data, which gives errors most of the time. This sounds like a padding oracle attack! We look for decryption calls of the form [data (full 16 bytes)][ciphertext block (16 bytes)] that succeed. If it succeeds, then the decryption must be correctly padded, and at this stage of the padding oracle attack, the last block must be all 16s, meaning that data ^ decrypt(ciphertext block) = [16]*16. We

**Expected:** we see encrypted ciphertext, and a bunch of calls to a web service that decrypts data, which gives errors most of the time.

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2016/crypto150-hackpad/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2016/crypto150-hackpad/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
