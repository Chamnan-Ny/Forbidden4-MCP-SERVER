# Shop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9820A269FB3245A1`
> Repository: vivian-dai/PicoCTF2021-Writeup
> Original path: Reverse Engineering/Shop/README.md
> Source: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Reverse%20Engineering/Shop/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Points: 50 Category: Reverse Engineering

## Concept

Points: 50 Category: Reverse Engineering

## Objective

Reproduce the documented solution for Shop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach

## Tools

netcat, python

## Phases

### analysis: Approach

I connected to nc mercury.picoctf.net 34938 and played around for a bit. There's only 40 coins in circulation which means the 100 coin flag is not something that can be bought. After playing around for a bit, I sold a negative number of item.... and ended up with a negative value for money. Through this I realized I should also be able to buy negative numbers of items since the shop probably only checks if there are less than how many items are in their stock. I bought a negative number of items

**Expected:** You have 40 coins
        Item            Price   Count
(0) Quiet Quiches       10      12
(1) Average Apple       15      8
(2) Fruitful Flag       100     1
(3) Sell an Item
(4) Exit
Choose an option:
...
Flag is:  [112 105 99 111 67 84 70 123 98 52 100 95 98 114 111 103 114 97 109 109 101 114 95 98 97 54 98 56 99 100 102 125]

## Source

- Repository: `vivian-dai/PicoCTF2021-Writeup`
- Path: `Reverse Engineering/Shop/README.md`
- Commit: `628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8`
- URL: https://github.com/vivian-dai/PicoCTF2021-Writeup/blob/628e5eb69d504234fcb1581cb4c7d3d8c09b4fb8/Reverse%20Engineering/Shop/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
