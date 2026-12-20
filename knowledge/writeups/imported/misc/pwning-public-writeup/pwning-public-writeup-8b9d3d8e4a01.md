# pwn80 calcpop

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FE59ED5A9C415E1`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/pwn80-calcpop/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/pwn80-calcpop/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

calcpop is a simple calculator application with a stack buffer overflow bug.

## Concept

calcpop is a simple calculator application with a stack buffer overflow bug.

## Objective

Reproduce the documented solution for pwn80 calcpop and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Since no protections are enabled, we can simply overwrite the return address of main with the address of our buffer, which is conveniently printed to us if our input does not contain a space. First we obtain this stack address, then we overflow and overwrite the return address with our buffer address plus 8. This is to leave room for us to enter exit on the next iteration to trigger the return from main. See solve.py for the finished exploit.

**Expected:** return address of main with the address of our buffer, which is conveniently printed to us if our input does not contain a space.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/pwn80-calcpop/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/pwn80-calcpop/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
