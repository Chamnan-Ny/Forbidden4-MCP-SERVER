# Virtual Machine 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A82AD6CAA8653CE4`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2023/Reverse_Engineering/Virtual_Machine_0.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Virtual_Machine_0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/385

## Concept

Challenge link: https://learn.cylabacademy.org/library/385

## Objective

Reproduce the documented solution for Virtual Machine 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Get the flag

## Tools

python, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/385

**Expected:** Level: Medium
Points: 100
Tags: picoCTF 2023, Reverse Engineering, Analog
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES
 
Description:
Can you crack this black box?

We grabbed this design doc from enemy servers: Download. 

We know that the rotation of the red axle is input and the rotation of the blue axle is output. 
The following input gives the flag as output: Download.
 
Hints:
1. Rotating the axle that number of times is obviously not feasible. 
   Can you model the mathematical relationship between red and blue?

### flag_recovery: Get the flag

The difference in the number of cogs is 5 (40 / 8 = 5). Then calculate an assumed hex-encoded flag in Python For additional information, please see the references below.

```python
>>> input = 39722847074734820757600524178581224432297292490103996089444214757432940313
>>> difference = 5
>>> hex_flag = hex(input * difference)[2:]
>>> bytes.fromhex(hex_flag).decode()
'<REDACTED_FLAG>'
>>>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2023/Reverse_Engineering/Virtual_Machine_0.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2023/Reverse_Engineering/Virtual_Machine_0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
