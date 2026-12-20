# WireVault — course sur le crédit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EF2FAE467C394B93`
> Repository: Legeek117/battlectf2026_writeups
> Original path: writeups/web/wirevault.md
> Source: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/web/wirevault.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

L’endpoint d’administration révèle parfois un code lorsqu’il répond depuis le cache. La validation du code et sa consommation sont deux opérations séparées. Le limiteur de requêtes, lui, normalise différemment certaines variantes de chemin.

## Concept

L’endpoint d’administration révèle parfois un code lorsqu’il répond depuis le cache. La validation du code et sa consommation sont deux opérations séparées. Le limiteur de requêtes, lui, normalise différemment certaines variantes de chemin.

## Objective

Reproduce the documented solution for WireVault — course sur le crédit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Phases

### exploitation: Exploitation

Je crée un compte ordinaire, attends une réponse HIT, puis envoie le même code sur des requêtes concurrentes dont les chemins diffèrent uniquement par leur casse. Plusieurs requêtes franchissent la vérification avant que le solde ne soit débité. Le solde obtenu permet d’acheter le produit premium. La réponse de l’achat contient le flag.

## Source

- Repository: `Legeek117/battlectf2026_writeups`
- Path: `writeups/web/wirevault.md`
- Commit: `22ceb19d52c85bcfcd4bdc0c2395ebe352178bad`
- URL: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/web/wirevault.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
