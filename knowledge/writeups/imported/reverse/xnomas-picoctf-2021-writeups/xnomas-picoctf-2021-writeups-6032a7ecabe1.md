# Transformation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-79FF9D1312422480`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: Transformation/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Transformation/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You could simply use [cyberchef]() on the magic setting, and get the flag <REDACTED_FLAG>. Or use this:

## Concept

You could simply use [cyberchef]() on the magic setting, and get the flag <REDACTED_FLAG>. Or use this:

## Objective

Reproduce the documented solution for Transformation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

cyberchef

## Phases

### exploitation: Solution

You could simply use [cyberchef]() on the magic setting, and get the flag <REDACTED_FLAG>. Or use this:

```py
decode = '灩捯䍔䙻ㄶ形楴獟楮獴㌴摟潦弸彥ㄴㅡて㝽'
print(decode.encode('utf-16-be'))
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `Transformation/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/Transformation/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
