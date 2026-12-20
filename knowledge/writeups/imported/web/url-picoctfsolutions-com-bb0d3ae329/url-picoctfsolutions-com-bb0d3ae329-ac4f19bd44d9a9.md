# RPS picoCTF 2022 Solution - picoctf 2022 rps

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D161A6EDB863BE6`
> Repository: url/picoctfsolutions-com-bb0d3ae329
> Original path: https://picoctfsolutions.com/picoctf-2022-rps
> Source: https://picoctfsolutions.com/picoctf-2022-rps
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Win 5 rounds of rock-paper-scissors against a server-side randomized opponent. The vulnerability: the server checks if the winning move name is a substring of your input string, not whether your input exactly equals a valid move.

## Concept

Win 5 rounds of rock-paper-scissors against a server-side randomized opponent. The vulnerability: the server checks if the winning move name is a substring of your input string, not whether your input exactly equals a valid move.

## Objective

Apply the documented picoctf 2022 rps technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Win 5 rounds of rock-paper-scissors against a server-side randomized opponent. The vulnerability: the server checks if the winning move name is a substring of your input string, no
- picoctf 2022 rps

## Tools

netcat

## Phases

### analysis: Recognize picoctf 2022 rps

Win 5 rounds of rock-paper-scissors against a server-side randomized opponent. The vulnerability: the server checks if the winning move name is a substring of your input string, not whether your input exactly equals a valid move.

### exploitation: picoctf 2022 rps

Apply the documented picoctf 2022 rps technique with challenge-specific parameters and inspect the result.

```bash
nc
 saturn.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-bb0d3ae329`
- Path: `https://picoctfsolutions.com/picoctf-2022-rps`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-rps

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
