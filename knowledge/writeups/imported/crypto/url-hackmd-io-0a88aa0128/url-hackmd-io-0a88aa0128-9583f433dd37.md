# Codegate CTF 2025 Preliminary Writeup - Project Sekai - HackMD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2C520C196500AB23`
> Repository: url/hackmd-io-0a88aa0128
> Original path: https://hackmd.io/@sahuang/HJQUd5B6Jl
> Source: https://hackmd.io/@sahuang/HJQUd5B6Jl
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

There's no one single solve script for this because the work was done on an ad-hoc basis over a few different jupyter notebooks. But basically, first is recover the unknown parameters (a,b,n) in the same way as LCGs: resultant out the a,b and take gcds to solve for n. Then EllipticCurve(Zmod(n),[a,b])(x0,y0) * 2 fails for some reason to do with unable to invert. This usually happens when n has a common factor with something. In fact we find n has a common factor with a,b,o. And by extracting these out we find that n is of the form: This splits the problem into four smaller elliptic curves E0,E1,E2,E3, each defined on Zmod(some prime power). The higher powers can be lifted, so we only need to

## Concept

There's no one single solve script for this because the work was done on an ad-hoc basis over a few different jupyter notebooks. But basically, first is recover the unknown parameters (a,b,n) in the same way as LCGs: resultant out the a,b and take gcds to solve for n. Then EllipticCurve(Zmod(n),[a,b])(x0,y0) * 2 fails for some reason to do with unable to invert. This usually happens when n has a common factor with something. In fact we find n has a common factor with a,b,o. And by extracting these out we find that n is of the form: This splits the problem into four smaller elliptic curves E0,E1,E2,E3, each defined on Zmod(some prime power). The higher powers can be lifted, so we only need to

## Objective

Reproduce the documented solution for Codegate CTF 2025 Preliminary Writeup - Project Sekai - HackMD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- These Walls
- These Walls (command 2)
- These Walls (command 3)

## Tools

python, pwntools, gdb, checksec, file, z3

## Phases

### analysis: These Walls

There's no one single solve script for this because the work was done on an ad-hoc basis over a few different jupyter notebooks. But basically, first is recover the unknown parameters (a,b,n) in the same way as LCGs: resultant out the a,b and take gcds to solve for n. Then EllipticCurve(Zmod(n),[a,b])(x0,y0) * 2 fails for some reason to do with unable to invert. This usually happens when n has a common factor with something. In fact we find n has a common factor with a,b,o. And by extracting the

Documented artifact:
n = p0^3 * p1^1 * p2^2 * p3^2

### analysis: These Walls (command 2)

There's no one single solve script for this because the work was done on an ad-hoc basis over a few different jupyter notebooks. But basically, first is recover the unknown parameters (a,b,n) in the same way as LCGs: resultant out the a,b and take gcds to solve for n. Then EllipticCurve(Zmod(n),[a,b])(x0,y0) * 2 fails for some reason to do with unable to invert. This usually happens when n has a common factor with something. In fact we find n has a common factor with a,b,o. And by extracting the

Documented artifact:
factors = [(2717597692908121319788497985451, 3), (3562548874780288796769030192977, 1), (3692983360407686094702508373879, 2), (324094280281900209908870811008292068290746348301400744740589987, 2)]

### analysis: These Walls (command 3)

There's no one single solve script for this because the work was done on an ad-hoc basis over a few different jupyter notebooks. But basically, first is recover the unknown parameters (a,b,n) in the same way as LCGs: resultant out the a,b and take gcds to solve for n. Then EllipticCurve(Zmod(n),[a,b])(x0,y0) * 2 fails for some reason to do with unable to invert. This usually happens when n has a common factor with something. In fact we find n has a common factor with a,b,o. And by extracting the

Documented artifact:
s = 1688818121111580066310934554129 (mod E1.order())

## Source

- Repository: `url/hackmd-io-0a88aa0128`
- Path: `https://hackmd.io/@sahuang/HJQUd5B6Jl`
- Commit: ``
- URL: https://hackmd.io/@sahuang/HJQUd5B6Jl

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
