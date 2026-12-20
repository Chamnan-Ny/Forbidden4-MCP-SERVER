# Changement de canal - SOLUTION

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDD21B89FFF63848`
> Repository: BreizhCTF/breizhctf-2025
> Original path: hardware/changement-canal/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/hardware/changement-canal/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Un collègue a découvert comment fonctionnait le dispositif CTCSS qui permet à plusieurs utilisateurs de partager une même fréquence radio sans s'interférer, en créant artificiellement des canaux. Il a décidé d'utiliser ce mécanisme pour communiquer discrètement avec ses amis. Il a créé un dispositif qui joue une musique en changeant de canal toutes les trois secondes. Une émission sur le canal 1 désigne la transmission la lettre A, le canal 2 pour la lettre B, etc. jusqu'au canal 26 pour la lettre Z. Une pause sans canal entre deux lettres correspond à un espace (représenté par un _ dans le flag). Vous avez allumé votre talkie-walkie et entendu la musique envoyée par son dispositif. Retrouve

## Concept

Un collègue a découvert comment fonctionnait le dispositif CTCSS qui permet à plusieurs utilisateurs de partager une même fréquence radio sans s'interférer, en créant artificiellement des canaux. Il a décidé d'utiliser ce mécanisme pour communiquer discrètement avec ses amis. Il a créé un dispositif qui joue une musique en changeant de canal toutes les trois secondes. Une émission sur le canal 1 désigne la transmission la lettre A, le canal 2 pour la lettre B, etc. jusqu'au canal 26 pour la lettre Z. Une pause sans canal entre deux lettres correspond à un espace (représenté par un _ dans le flag). Vous avez allumé votre talkie-walkie et entendu la musique envoyée par son dispositif. Retrouve

## Objective

Reproduce the documented solution for Changement de canal - SOLUTION and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Résolution

## Tools

python, audacity

## Phases

### exploitation: Résolution

Sur l'article lié dans l'énoncé on peut retrouver les fréquences des canaux. On peut confirmer ces fréquences avec un autre site : http://pmr446.free.fr/index_codage_ctcss.htm On commence par convertir record.mp3 en wav (avec Audacity par exemple), ça sera plus facile à ouvrir en Python. On donne un prompt à ChatGPT tel que *Fais un programme Python pour faire la FFT d'un signal dans un fichier wav et indiquer la fréquence (entre 67 Hz et 163 Hz) avec la plus grande amplitude pour chaque tranche

**Expected:** _LES_CANAUX_CTCSS_NE_SONT_PAS_CONFIDENTIELS_DU_TOUT______O______

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `hardware/changement-canal/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/hardware/changement-canal/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
