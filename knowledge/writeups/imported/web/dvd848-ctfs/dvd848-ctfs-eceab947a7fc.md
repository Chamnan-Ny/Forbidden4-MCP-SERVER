# Golly Gee Willikers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-75CEDE5CB5F7AB1D`
> Repository: Dvd848/CTFs
> Original path: 2019_SunshineCTF/Golly_Gee_Willikers.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_SunshineCTF/Golly_Gee_Willikers.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2019 SunshineCTF
**Difficulty:** 

## Description

Someone sent me this weird file and I don't understand it. It's freaking me out, this isn't a game! Please help me figure out what's in this file.

## Concept

Someone sent me this weird file and I don't understand it. It's freaking me out, this isn't a game! Please help me figure out what's in this file.

## Objective

Reproduce the documented solution for Golly Gee Willikers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

After spending a while trying to analyze the patterns in the file and searching for creative ways to decode anything, I switched tactics and searched Google for the only thing that seemed searchable: "B3/S23". It turns out that this is a rule in Conway's Game of Life - A cellular automaton model. The "B3/S23" notation means that: A cell is Born if it has exactly 3 neighbours, Survives if it has 2 or 3 living neighbours, and dies otherwise The next step was searching for "rule = B3/S23", and this

Documented artifact:
$$$$13b2o2bo2bo4bo15b2o6bo6b2o11bo2b2o$b2obobob2o3bo2b3ob2o2b2o
3b2o5bobobobob2o2b3o6bo2b2o3b2ob3o2bo$2o2bobobobobo4bo2bobo2bo2b2o6b3o
bobobobo2bo7bo3b2ob2o3bo4bo$b2obobobobo2bo3bo2bobo2bo3b2o5b3obobobobo
2bo7bo2bobo2b2o2bo3bo$2o3b2obobo2b2o2b2obobo2bo2b2o2b3ob3ob2o2bobo2b2o
b3ob3ob3ob2o3b2ob2o!

**Expected:** we see: This is good progress, but it doesn't really look like a flag.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_SunshineCTF/Golly_Gee_Willikers.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_SunshineCTF/Golly_Gee_Willikers.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
