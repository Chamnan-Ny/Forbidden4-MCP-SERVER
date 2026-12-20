# insufficient

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ED97BB12B7928763`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/insufficient/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/insufficient/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

Public 2022 11 12 secconquals write-up for insufficient.

## Concept

Public 2022 11 12 secconquals write-up for insufficient.

## Objective

Reproduce the documented solution for insufficient and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, z3, sage

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
f(x, y, z) = c[0]*x + c[1]*x^2 + c[2]*x^3
           + c[3]*y + c[4]*y^2 + c[5]*y^3
           + c[6]*z + c[7] mod p

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** A = [ c[0]  c[1]  c[2]  c[3]  c[4]  c[5]  1  0  0  0  -f(x0, y0, z0)]
    [ c[0]  c[1]  c[2]  c[3]  c[4]  c[5]  0  1  0  0  -f(x1, y1, z1)]
    [ c[0]  c[1]  c[2]  c[3]  c[4]  c[5]  0  0  1  0  -f(x2, y2, z2)]
    [ c[0]  c[1]  c[2]  c[3]  c[4]  c[5]  0  0  0  1  -f(x3, y3, z3)]

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
b = [ x'  x''  x'''  y'  y''  y'''  z0*c[6]+c[7]  0  0  0  1]

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
C = 2**128
m[0]  = [*(x    for (x, y), w in shares), C, 0, 0, 0, 0, 0, 0   ]
m[1]  = [*(x**2 for (x, y), w in shares), 0, C, 0, 0, 0, 0, 0   ]
m[2]  = [*(x**3 for (x, y), w in shares), 0, 0, C, 0, 0, 0, 0   ]
m[3]  = [*(y    for (x, y), w in shares), 0, 0, 0, C, 0, 0, 0   ]
m[4]  = [*(y**2 for (x, y), w in shares), 0, 0, 0, 0, C, 0, 0   ]
m[5]  = [*(y**3 for (x, y), w in shares), 0, 0, 0, 0, 0, C, 0   ]
m[6]  = [*(-w   for (x, y), w in shares), 0, 0, 0, 0, 0, 0, C**2]
m[7]  = [p, 0, 0, 0                     , 0, 0, 0, 0, 0, 0, 0   ]
m[8]  = [0, p, 0, 0                     , 0, 0, 0, 0, 0, 0, 0   ]
m[9]  = [0, 0, p, 0                     , 0, 0, 0, 0, 0, 0, 0   ]
m[10] = [0, 0, 0, p                     , 0, 0, 0, 0, 0, 0, 0   ]

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** [ -(z0*c[6]+c[7]) -(z1*c[6]+c[7]) -(z2*c[6]+c[7]) -(z3*c[6]+c[7]) x' x'' x''' y' y'' y''' ]

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/insufficient/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/insufficient/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
