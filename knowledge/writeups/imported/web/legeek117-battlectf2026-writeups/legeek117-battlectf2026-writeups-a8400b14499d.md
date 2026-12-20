# ClearHouse — chaîne GraphQL vers RCE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C66F8E493BBEA983`
> Repository: Legeek117/battlectf2026_writeups
> Original path: writeups/web/clearhouse.md
> Source: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/web/clearhouse.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** Unknown
**Difficulty:** 

## Description

L’API GraphQL expose une lecture d’objets par identifiant sans vérifier que l’objet appartient à la session courante. Cette IDOR donne accès aux données internes et aux chemins utilisés par le service de génération de rapports.

## Concept

L’API GraphQL expose une lecture d’objets par identifiant sans vérifier que l’objet appartient à la session courante. Cette IDOR donne accès aux données internes et aux chemins utilisés par le service de génération de rapports.

## Objective

Reproduce the documented solution for ClearHouse — chaîne GraphQL vers RCE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Chaîne d’exploitation

## Phases

### recon: Reconnaissance

L’API GraphQL expose une lecture d’objets par identifiant sans vérifier que l’objet appartient à la session courante. Cette IDOR donne accès aux données internes et aux chemins utilisés par le service de génération de rapports.

### exploitation: Chaîne d’exploitation

Le champ de chemin accepte une traversée après normalisation incomplète. La lecture d’un fichier de configuration fournit le jeton attendu par le service interne. Une requête GraphQL peut alors appeler le générateur de rapport avec ce jeton. Le générateur utilise une version vulnérable de js-yaml et accepte un objet YAML dont la conversion toJSON exécute du JavaScript. Le payload combine l’IDOR, la traversée et cette désérialisation pour obtenir l’exécution de commandes côté serveur.

## Source

- Repository: `Legeek117/battlectf2026_writeups`
- Path: `writeups/web/clearhouse.md`
- Commit: `22ceb19d52c85bcfcd4bdc0c2395ebe352178bad`
- URL: https://github.com/Legeek117/battlectf2026_writeups/blob/22ceb19d52c85bcfcd4bdc0c2395ebe352178bad/writeups/web/clearhouse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
