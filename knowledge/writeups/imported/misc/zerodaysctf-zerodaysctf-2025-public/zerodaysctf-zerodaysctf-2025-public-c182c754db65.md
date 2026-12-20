# UnderstandingJack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9385A05F8E5D7CED`
> Repository: ZeroDaysCTF/ZeroDaysCTF_2025_Public
> Original path: Misc/UnderstandingJack/solution.md
> Source: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Misc/UnderstandingJack/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** ZeroDaysCTF 2025 Public
**Difficulty:** 

## Description

Then just run it in an interpeter like https://copy.sh/brainfuck/

## Concept

Then just run it in an interpeter like https://copy.sh/brainfuck/

## Objective

Reproduce the documented solution for UnderstandingJack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
cat original.bf | sed 's/>/ DRINK /g;s/\+/ ARSE /g;s/-/ FECK /g;s/\[/ GIRLS /g;s/</ BRICK /g;s/\./ OFF /g;s/\]/ WHAT /g' | sed 's/ \+/ /g'
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
cat file.txt | sed 's/ *DRINK */>/g;s/ *ARSE */\+/g;s/ *FECK */-/g;s/ *GIRLS */\[/g;s/ *BRICK */</g;s/ *OFF */\./g;s/ *WHAT */\]/g'
```

## Source

- Repository: `ZeroDaysCTF/ZeroDaysCTF_2025_Public`
- Path: `Misc/UnderstandingJack/solution.md`
- Commit: `5cd356dda8f8fd43c467819821f199347cd6bb27`
- URL: https://github.com/ZeroDaysCTF/ZeroDaysCTF_2025_Public/blob/5cd356dda8f8fd43c467819821f199347cd6bb27/Misc/UnderstandingJack/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
