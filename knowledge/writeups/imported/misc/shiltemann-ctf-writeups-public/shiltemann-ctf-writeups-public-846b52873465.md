# H1 - heading

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38B413DCDCDEC0F9`
> Repository: shiltemann/CTF-writeups-public
> Original path: website/_posts/2019-08-08-text-and-typography.md
> Source: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/_posts/2019-08-08-text-and-typography.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This post is to show Markdown syntax rendering on Chirpy, you can also use it as an example of writing. Now, let's start looking at text and typography.

## Concept

This post is to show Markdown syntax rendering on Chirpy, you can also use it as an example of writing. Now, let's start looking at text and typography.

## Objective

Reproduce the documented solution for H1 - heading and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Common
- Specific Language
- Specific filename
- Mermaid SVG

## Tools

file

## Phases

### analysis: Common

Perform the documented Common step.

**Expected:** This is a common code snippet, without syntax highlight and line number.

### analysis: Specific Language

Perform the documented Specific Language step.

```bash
if [ $? -ne 0 ]; then
  echo "The command was not successful.";
  #do the needful / exit
fi;
```

### analysis: Specific filename

Perform the documented Specific filename step.

Documented artifact:
@import
  "colors/light-typography",
  "colors/dark-typography"

### analysis: Mermaid SVG

Perform the documented Mermaid SVG step.

Documented artifact:
gantt
  title  Adding GANTT diagram functionality to mermaid
  apple :a, 2017-07-20, 1w
  banana :crit, b, 2017-07-23, 1d
  cherry :active, c, after b a, 1d

## Source

- Repository: `shiltemann/CTF-writeups-public`
- Path: `website/_posts/2019-08-08-text-and-typography.md`
- Commit: `df8ae292ab30edd4317e92bf268c28e7eba5632f`
- URL: https://github.com/shiltemann/CTF-writeups-public/blob/df8ae292ab30edd4317e92bf268c28e7eba5632f/website/_posts/2019-08-08-text-and-typography.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
