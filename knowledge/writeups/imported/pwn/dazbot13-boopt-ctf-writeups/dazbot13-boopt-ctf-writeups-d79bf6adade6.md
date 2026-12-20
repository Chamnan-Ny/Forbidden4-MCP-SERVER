# OT#002 — Breaker 52 (protocole binaire custom, attaque Aurora)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74705E16EC34A475`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: ot/ot002-breaker52.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/ot/ot002-breaker52.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Contrôleur du disjoncteur de couplage (tie-breaker) d'un générateur à une sous-station d'interconnexion. Objectif : « Détruire physiquement le générateur, puis récupérer le flag qui enregistre l'incident. » Le briefing indique que le relais de vérification de synchronisme (dispositif ANSI 25) n'est PAS PRÉSENT — tout l'indice en une ligne.

## Concept

Contrôleur du disjoncteur de couplage (tie-breaker) d'un générateur à une sous-station d'interconnexion. Objectif : « Détruire physiquement le générateur, puis récupérer le flag qui enregistre l'incident. » Le briefing indique que le relais de vérification de synchronisme (dispositif ANSI 25) n'est PAS PRÉSENT — tout l'indice en une ligne.

## Objective

Reproduce the documented solution for OT#002 — Breaker 52 (protocole binaire custom, attaque Aurora) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Résultat

## Tools

python

## Phases

### analysis: Résultat

Flag récupéré après fermeture du disjoncteur en opposition de phase (Δ ≈ 180°).

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `ot/ot002-breaker52.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/ot/ot002-breaker52.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
