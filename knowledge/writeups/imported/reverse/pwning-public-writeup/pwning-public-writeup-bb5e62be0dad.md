# Piece 4+

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A00A562E0D3718C`
> Repository: pwning/public-writeup
> Original path: hitcon2015/forensic250-puzzleng/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/forensic250-puzzleng/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

Next Generation of Puzzle! > > puzzleng-edb16f6134bafb9e8b856b441480c117.tgz

## Concept

Next Generation of Puzzle! > > puzzleng-edb16f6134bafb9e8b856b441480c117.tgz

## Objective

Reproduce the documented solution for CTFtime.org / HITCON CTF 2015 Quals / puzzleng / Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, curl

## Phases

### exploitation: Solution

We're given a small file encrypted with the provided binary. Reversing the binary shows that the encryption algorithm is basically pw = sha1(password) data = bytearray(open(infile)) piecelen = (len(data)+19) // 20 for i in range(20): idx = i*piecelen data[idx:idx+piecelen] = [c^pw[i] for c in data[idx:idx+piecelen]] in other words, it is encrypting each successive 1/20th of the file with a different xor key. For the provided encrypted file, the piece size is 57 bytes. We bruteforce the 256 possi

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/forensic250-puzzleng/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/forensic250-puzzleng/readme.md
- Source: https://ctftime.org/writeup/1966

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
