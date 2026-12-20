# Picker II picoGym Exclusive Solution - picogym exclusive picker ii

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0A922F6A896B3009`
> Repository: url/picoctfsolutions-com-96838ae22d
> Original path: https://picoctfsolutions.com/picogym-exclusive-picker-ii
> Source: https://picoctfsolutions.com/picogym-exclusive-picker-ii
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Picker II adds a simple blacklist so you cannot type win directly, but eval still executes arbitrary Python expressions. Abuse the file read inside win() yourself.

## Concept

Picker II adds a simple blacklist so you cannot type win directly, but eval still executes arbitrary Python expressions. Abuse the file read inside win() yourself.

## Objective

Apply the documented picogym exclusive picker ii technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Picker II adds a simple blacklist so you cannot type win directly, but eval still executes arbitrary Python expressions. Abuse the file read inside win() yourself.
- picogym exclusive picker ii

## Tools

wget, python, file

## Phases

### analysis: Recognize picogym exclusive picker ii

Picker II adds a simple blacklist so you cannot type win directly, but eval still executes arbitrary Python expressions. Abuse the file read inside win() yourself.

### exploitation: picogym exclusive picker ii

Apply the documented picogym exclusive picker ii technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/523/picker-II.py
```

### analysis: picogym exclusive picker ii (implementation 2)

Apply the documented picogym exclusive picker ii technique with challenge-specific parameters and inspect the result.

```bash
cat
 picker-II.py
```

## Source

- Repository: `url/picoctfsolutions-com-96838ae22d`
- Path: `https://picoctfsolutions.com/picogym-exclusive-picker-ii`
- Commit: ``
- URL: https://picoctfsolutions.com/picogym-exclusive-picker-ii

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
