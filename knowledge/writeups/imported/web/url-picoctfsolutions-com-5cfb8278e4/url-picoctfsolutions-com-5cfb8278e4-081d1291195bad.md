# basic-file-exploit picoCTF 2022 Solution - picoctf 2022 basic file exploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE4DDD123E7E9376`
> Repository: url/picoctfsolutions-com-5cfb8278e4
> Original path: https://picoctfsolutions.com/picoctf-2022-basic-file-exploit
> Source: https://picoctfsolutions.com/picoctf-2022-basic-file-exploit
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A netcat binary lets you write and read back numbered entries. The read path parses your entry number with strtol, which returns 0 for non-numeric input. There is a hidden branch that prints the flag when the entry number is 0, but the read code only runs once at least one entry exists. So: create one dummy entry, then read with a non-numeric value to land on entry 0 and dump the flag.

## Concept

A netcat binary lets you write and read back numbered entries. The read path parses your entry number with strtol, which returns 0 for non-numeric input. There is a hidden branch that prints the flag when the entry number is 0, but the read code only runs once at least one entry exists. So: create one dummy entry, then read with a non-numeric value to land on entry 0 and dump the flag.

## Objective

Apply the documented picoctf 2022 basic file exploit technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A netcat binary lets you write and read back numbered entries. The read path parses your entry number with strtol, which returns 0 for non-numeric input. There is a hidden branch t
- picoctf 2022 basic file exploit

## Tools

netcat

## Phases

### analysis: Recognize picoctf 2022 basic file exploit

A netcat binary lets you write and read back numbered entries. The read path parses your entry number with strtol, which returns 0 for non-numeric input. There is a hidden branch that prints the flag when the entry number is 0, but the read code only runs once at least one entry exists. So: create one dummy entry, then read with a non-numeric value to land on entry 0 and dump the flag.

### exploitation: picoctf 2022 basic file exploit

Apply the documented picoctf 2022 basic file exploit technique with challenge-specific parameters and inspect the result.

```bash
nc
 saturn.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-5cfb8278e4`
- Path: `https://picoctfsolutions.com/picoctf-2022-basic-file-exploit`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-basic-file-exploit

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
