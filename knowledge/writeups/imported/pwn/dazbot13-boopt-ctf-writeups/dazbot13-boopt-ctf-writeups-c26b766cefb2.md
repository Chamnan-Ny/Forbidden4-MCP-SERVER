# PWN#Zeta — CHERI purecap vault (scratch credential escalation)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FE46EDDB8D4DD9A`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: pwn/pwn-zeta.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn-zeta.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

Le service est un « vault terminal » compilé en mode CHERI purecap (CheriBSD). CHERI ajoute des capabilities hardware aux pointeurs : chaque pointeur porte ses bornes et ses permissions, ce qui empêche les corruptions mémoire classiques (buffer overflow, UAF avec déréférencement arbitraire, etc.). L'objectif est d'obtenir le message ACCESS GRANTED depuis la commande vault_open.

## Concept

Le service est un « vault terminal » compilé en mode CHERI purecap (CheriBSD). CHERI ajoute des capabilities hardware aux pointeurs : chaque pointeur porte ses bornes et ses permissions, ce qui empêche les corruptions mémoire classiques (buffer overflow, UAF avec déréférencement arbitraire, etc.). L'objectif est d'obtenir le message ACCESS GRANTED depuis la commande vault_open.

## Objective

Reproduce the documented solution for PWN#Zeta — CHERI purecap vault (scratch credential escalation) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag

## Tools

python

## Phases

### flag_recovery: Flag

Write-up par k1lls3vr4q — BUG|PWN CTF · PWN#Zeta.*

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `pwn/pwn-zeta.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn-zeta.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
