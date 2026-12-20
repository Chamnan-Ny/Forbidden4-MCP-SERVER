# Tamarin (re, 224p, 42 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCAD174A0FDF189C`
> Repository: p4-team/ctf
> Original path: 2020-09-19-tokyowesterns/tamarin/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-19-tokyowesterns/tamarin/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2020 09 19 Tokyowesterns
**Difficulty:** 

## Description

Public 2020 09 19 tokyowesterns write-up for Tamarin (re, 224p, 42 solved).

## Concept

Public 2020 09 19 tokyowesterns write-up for Tamarin (re, 224p, 42 solved).

## Objective

Reproduce the documented solution for Tamarin (re, 224p, 42 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
`Check.Func4` being the core flag check function. Generally, it cuts the input text into chunks and converts them into uints.
Those numbers are then inserted into hardcoded polynomials. These polynomials are then applied to randomly-generated data a large amount of times and checked against other hardcoded values.

Since the input data is random and the application works correctly every time, the final polynomials must have a "stale point" that match the expected final values.

Using a bit of math-foo we're then able to find the required input values:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** And get the flag:
`Xm4r1n_15_4bl3_70_6en3r4t3_N471v3_C0d3_w17h_VS_3n73rpr153_bu7_17_c0n741n5_D07_N3t_B1n4ry`

## Source

- Repository: `p4-team/ctf`
- Path: `2020-09-19-tokyowesterns/tamarin/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-19-tokyowesterns/tamarin/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
