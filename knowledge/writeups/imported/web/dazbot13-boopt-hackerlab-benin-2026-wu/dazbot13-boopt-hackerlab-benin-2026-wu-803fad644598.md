# Cagliostro : Web · LFI + JWT forge + WeasyPrint SSRF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62085AEBDC5BC46D`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: web/cagliostro.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/web/cagliostro.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Trois étapes en chaîne : un LFI via double URL-encoding pour lire .env, une forge JWT pour obtenir un compte admin, puis une SSRF via WeasyPrint pour atteindre un endpoint interne qui expose le flag.

## Concept

Trois étapes en chaîne : un LFI via double URL-encoding pour lire .env, une forge JWT pour obtenir un compte admin, puis une SSRF via WeasyPrint pour atteindre un endpoint interne qui expose le flag.

## Objective

Reproduce the documented solution for Cagliostro : Web · LFI + JWT forge + WeasyPrint SSRF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Lecture du .env via LFI
- Lecture du .env via LFI (command 2)
- Forge JWT admin
- SSRF via WeasyPrint

## Tools

python

## Phases

### analysis: Lecture du .env via LFI

L'application expose un endpoint de téléchargement avec un paramètre f= pour le nom de fichier. Un filtre bloque les traversées de répertoire simples (../), mais ne gère pas le double encodage : Le serveur décode une première fois et obtient %2e%2e%2f..., puis décode à nouveau lors de l'ouverture du fichier, ce qui donne ../../app/.env. Le fichier contient :

Documented artifact:
GET /download?f=%252e%252e%252f%252e%252e%252f%252e%252e%252fapp%252f.env

### analysis: Lecture du .env via LFI (command 2)

L'application expose un endpoint de téléchargement avec un paramètre f= pour le nom de fichier. Un filtre bloque les traversées de répertoire simples (../), mais ne gère pas le double encodage : Le serveur décode une première fois et obtient %2e%2e%2f..., puis décode à nouveau lors de l'ouverture du fichier, ce qui donne ../../app/.env. Le fichier contient :

Documented artifact:
JWT_SECRET=cagliostro-s3cr3t-2026

### analysis: Forge JWT admin

Avec le secret récupéré, on forge un token HS256 avec role=admin : Le token donne accès aux fonctionnalités admin, dont la génération de PDF via WeasyPrint.

```python
import jwt
token = <REDACTED_SECRET>"sub": "attacker", "role": "admin"}, "cagliostro-s3cr3t-2026", algorithm="HS256")
```

### analysis: SSRF via WeasyPrint

Le générateur de PDF accepte un champ description qui est injecté dans le template HTML sans échappement (|safe dans Jinja2). WeasyPrint résout les balises lors du rendu : WeasyPrint fait une requête interne vers 127.0.0.1:8080/flag et l'inclut dans le PDF en pièce jointe. L'endpoint /flag n'est accessible que depuis localhost. Le PDF retourné contient le flag en pièce jointe : Note : le flag se termine par }} dans la réponse brute : un seul } fait partie du format, l'autre est un artefact du te

Documented artifact:

### analysis: SSRF via WeasyPrint (command 2)

Le générateur de PDF accepte un champ description qui est injecté dans le template HTML sans échappement (|safe dans Jinja2). WeasyPrint résout les balises lors du rendu : WeasyPrint fait une requête interne vers 127.0.0.1:8080/flag et l'inclut dans le PDF en pièce jointe. L'endpoint /flag n'est accessible que depuis localhost. Le PDF retourné contient le flag en pièce jointe : Note : le flag se termine par }} dans la réponse brute : un seul } fait partie du format, l'autre est un artefact du te

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `web/cagliostro.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/web/cagliostro.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
