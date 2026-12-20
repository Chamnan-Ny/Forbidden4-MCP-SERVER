# re100 danklang

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74432CCA0CC74973`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/re100-danklang/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/re100-danklang/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

if you see this task while scroling you have been visited by the reversing task of the 9447 ctf good flags and points will come to you but only if you submit '<REDACTED_FLAG>' to this task.

## Concept

if you see this task while scroling you have been visited by the reversing task of the 9447 ctf good flags and points will come to you but only if you submit '<REDACTED_FLAG>' to this task.

## Objective

Reproduce the documented solution for re100 danklang and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings

## Phases

### exploitation: Solution

This is a short program written in an unknown meme-based language. Googling for some of the constant strings in the program "wewlad" "done implying" leads us to https://github.com/jfeng41/greentext, an implementation of a programming language called "greentext". This is an esoteric programming language which resembles 4chan's "greentext" quote memes. The provided program doesn't use loops, only recursion, and under the greentext interpreter runs *very* slowly. So we have to figure out what the f

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/re100-danklang/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/re100-danklang/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
