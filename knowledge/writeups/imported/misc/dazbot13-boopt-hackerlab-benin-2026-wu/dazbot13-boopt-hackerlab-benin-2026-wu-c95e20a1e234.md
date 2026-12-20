# The Fall of JANUS : Q9 · Hidden Treasure (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BFDA01302D8B553C`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: janus/09-hidden-treasure.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/09-hidden-treasure.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Dans requisitoire_ministere_public.pdf (déchiffré), une string en blanc sur blanc à la fin du doc = base64 inversé → le flag. Flag : <REDACTED_FLAG>

## Concept

Dans requisitoire_ministere_public.pdf (déchiffré), une string en blanc sur blanc à la fin du doc = base64 inversé → le flag. Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for The Fall of JANUS : Q9 · Hidden Treasure (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploration
- Exploration (command 2)

## Tools

python

## Phases

### analysis: Exploration

Après avoir déchiffré tous les uploads du serveur en masse avec la clé JANUS : Tous les PDF sont des documents judiciaires inoffensifs sauf un : requisitoire_ministere_public.pdf pèse 1483 octets alors que les autres font ~700 octets. En l'extrayant via pdftotext -layout : La string en bas, invisible à l'œil (couleur blanche dans le PDF) est du base64 écrit à l'envers.

```bash
for f in uploads/*.enc; do python3 decrypt.py "$f"; done
```

### analysis: Exploration (command 2)

Après avoir déchiffré tous les uploads du serveur en masse avec la clé JANUS : Tous les PDF sont des documents judiciaires inoffensifs sauf un : requisitoire_ministere_public.pdf pèse 1483 octets alors que les autres font ~700 octets. En l'extrayant via pdftotext -layout : La string en bas, invisible à l'œil (couleur blanche dans le PDF) est du base64 écrit à l'envers.

Documented artifact:
REQUISITOIRE DU MINISTERE PUBLIC
Parquet pres le Tribunal de grande instance de Tervalis
...
Fait a Tervalis, le 8 novembre 2026.
Le substitut du procureur de la Republique.

                                   QfuNDZkFDafRHMu91cx81M0FDa39lbw81M0FDa3tnNyAjMCxES

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `janus/09-hidden-treasure.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/09-hidden-treasure.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
