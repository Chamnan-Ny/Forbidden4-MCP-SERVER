# speeds and feeds

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5884F8982CCC3BFC`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Reverse_Engineering/speeds_and_feeds.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/speeds_and_feeds.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/116

## Concept

Challenge link: https://learn.cylabacademy.org/library/116

## Objective

Reproduce the documented solution for speeds and feeds and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyze the output
- Analyze the output (command 2)

## Tools

netcat, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/116

**Expected:** Level: Medium
Points: ??
Tags: picoCTF 2021, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: RYAN RAMSEYER

Description:
There is something on my shop network running at nc mercury.picoctf.net 59953, but I can't tell what it is. 
Can you?

Hints:
1. What language does a CNC machine use?

### analysis: Analyze the output

We start by connecting to the service and watch the output A LOT of output in some unknown format. Let's save the output in a local file Now it's time to research what kind of format this is... It looks like it is something called G-code. Next, we need to find an online interpreter for it. NC Viewer is one.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/speeds_and_feeds]
└─$ nc mercury.picoctf.net 59953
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
G1X2.7586Y3.8621
G1X3.5862Y3.5862
G1X4.1379Y3.0345
G1X4.4138Y2.2069
G1X4.4138Y1.6552
G1X4.1379Y0.8276
G1X3.5862Y0.2759
G1X2.7586Y0.0000
```

**Expected:** output A LOT of output in some unknown format.

### analysis: Analyze the output (command 2)

We start by connecting to the service and watch the output A LOT of output in some unknown format. Let's save the output in a local file Now it's time to research what kind of format this is... It looks like it is something called G-code. Next, we need to find an online interpreter for it. NC Viewer is one.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Reverse_Engineering/speeds_and_feeds]
└─$ nc mercury.picoctf.net 59953 > speeds_and_feeds_output.txt
```

**Expected:** output A LOT of output in some unknown format.

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Reverse_Engineering/speeds_and_feeds.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Reverse_Engineering/speeds_and_feeds.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
