# Forky picoCTF 2019 Solution - picoctf 2019 forky

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-85CE1D70DB6858DD`
> Repository: url/picoctfsolutions-com-40d3293fe5
> Original path: https://picoctfsolutions.com/picoctf-2019-forky
> Source: https://picoctfsolutions.com/picoctf-2019-forky
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

In the function doStuff with parent and child processes, what does the child process return? There is no exploit here. This is a value-tracking exercise: the binary forks several times, every process adds the same constant to one shared integer, and you have to compute the final value, accounting for 32-bit signed overflow.

## Concept

In the function doStuff with parent and child processes, what does the child process return? There is no exploit here. This is a value-tracking exercise: the binary forks several times, every process adds the same constant to one shared integer, and you have to compute the final value, accounting for 32-bit signed overflow.

## Objective

Apply the documented picoctf 2019 forky technique when a challenge shows the same pattern.

## Prerequisites

- Strings ExtractorPull printable text from any binary, library, or image. ASCII and UTF-16 detection, configurable minimum length, flag-like highlight, no command line needed.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- In the function doStuff with parent and child processes, what does the child process return? There is no exploit here. This is a value-tracking exercise: the binary forks several t
- picoctf 2019 forky

## Tools

wget

## Phases

### analysis: Recognize picoctf 2019 forky

In the function doStuff with parent and child processes, what does the child process return? There is no exploit here. This is a value-tracking exercise: the binary forks several times, every process adds the same constant to one shared integer, and you have to compute the final value, accounting for 32-bit signed overflow.

### exploitation: picoctf 2019 forky

Apply the documented picoctf 2019 forky technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/Forky
```

### analysis: picoctf 2019 forky (implementation 2)

Apply the documented picoctf 2019 forky technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 Forky

## Source

- Repository: `url/picoctfsolutions-com-40d3293fe5`
- Path: `https://picoctfsolutions.com/picoctf-2019-forky`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-forky

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
