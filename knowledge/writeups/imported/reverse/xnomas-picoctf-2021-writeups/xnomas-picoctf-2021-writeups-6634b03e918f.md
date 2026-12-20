# Speeds and feeds

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ACCE291E4DAD7F46`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Speeds_and_feeds/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Speeds_and_feeds/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

We have a netcat command given... so how about just connect?

## Concept

We have a netcat command given... so how about just connect?

## Objective

Reproduce the documented solution for Speeds and feeds and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Netcat

## Tools

netcat, file

## Phases

### analysis: Netcat

We have a netcat command given... so how about just connect?

```bash
nc mercury.picoctf.net 16524
G17 G21 G40 G90 G64 P0.003 F50
G0Z0.1
G0Z0.1
G0X0.8276Y3.8621
G1Z0.1
G1X0.8276Y-1.9310
G0Z0.1
G0X1.1034Y3.8621
G1Z0.1
G1X1.1034Y-1.9310
G0Z0.1
G0X1.1034Y3.0345
G1Z0.1
G1X1.6552Y3.5862
G1X2.2069Y3.8621
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Speeds_and_feeds/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Speeds_and_feeds/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
