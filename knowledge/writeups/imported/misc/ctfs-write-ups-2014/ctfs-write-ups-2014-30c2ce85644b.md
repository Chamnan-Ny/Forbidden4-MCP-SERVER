# Pico CTF 2014 : Tyrannousaurus Hex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCD72A42E070187A`
> Repository: ctfs/write-ups-2014
> Original path: pico-ctf-2014/miscellaneous/tyrannosaurus-hex-10/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pico-ctf-2014/miscellaneous/tyrannosaurus-hex-10/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Pico CTF 2014
**Difficulty:** 

## Description

We have to convert the hexadecimal number 0x95f48ed9 to decimal and can do that by using printf: The flag is 2515832537.

## Concept

We have to convert the hexadecimal number 0x95f48ed9 to decimal and can do that by using printf: The flag is 2515832537.

## Objective

Reproduce the documented solution for Pico CTF 2014 : Tyrannousaurus Hex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

We have to convert the hexadecimal number 0x95f48ed9 to decimal and can do that by using printf: The flag is 2515832537.

```bash
printf "%d\n" 0x95f48ed9
2515832537
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `pico-ctf-2014/miscellaneous/tyrannosaurus-hex-10/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/pico-ctf-2014/miscellaneous/tyrannosaurus-hex-10/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
