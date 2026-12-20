# DiceCTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BF17C11705BA9B5`
> Repository: balsn/ctf_writeup
> Original path: 20220205-dicectf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20220205-dicectf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 20220205 Dicectf
**Difficulty:** 

## Description

https://gist.github.com/EricTsengTy/067d9abd0ea78debe01b862ac5ccc35f

## Concept

https://gist.github.com/EricTsengTy/067d9abd0ea78debe01b862ac5ccc35f

## Objective

Reproduce the documented solution for DiceCTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- pow-pow

## Tools

python, pwntools

## Phases

### analysis: pow-pow

https://gist.github.com/EricTsengTy/067d9abd0ea78debe01b862ac5ccc35f

```bash
Find b that
    b  =  2^(2^k)
    h  =  1
    g  =  b^M
    m  =  H(g, h)
s.t.
    m | M
then we can get pi by
    pi =  b^(-(M // m) * r)
where r = 2^(2^64) % m
```

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20220205-dicectf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20220205-dicectf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
