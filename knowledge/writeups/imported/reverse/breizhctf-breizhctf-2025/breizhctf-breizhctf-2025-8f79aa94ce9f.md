# Write-up : Bank-Simulator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D2788DA2BD7BAC8A`
> Repository: BreizhCTF/breizhctf-2025
> Original path: reverse/bank-simulator/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/bank-simulator/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Nous commençons par examiner le type de fichier fourni avec la commande file : Le fichier est un binaire ELF 64 bits pour Linux, lié dynamiquement et strippé, ce qui signifie que les symboles de débogage ont été supprimés.

## Concept

Nous commençons par examiner le type de fichier fourni avec la commande file : Le fichier est un binaire ELF 64 bits pour Linux, lié dynamiquement et strippé, ce qui signifie que les symboles de débogage ont été supprimés.

## Objective

Reproduce the documented solution for Write-up : Bank-Simulator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analyse initiale du binaire
- Exécution du programme
- Extraction des chaînes de caractères

## Tools

strings, file

## Phases

### analysis: Analyse initiale du binaire

Nous commençons par examiner le type de fichier fourni avec la commande file : Le fichier est un binaire ELF 64 bits pour Linux, lié dynamiquement et strippé, ce qui signifie que les symboles de débogage ont été supprimés.

```bash
file bank-simulator

bank-simulator: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e54bba1560a88b8c9e17322fd9e0acf87636e741, for GNU/Linux 3.2.0, stripped
```

### analysis: Exécution du programme

Lancer l'exécutable affiche une interface simulant une procédure bancaire kafkaïenne : Le programme attend une entrée utilisateur, qui semble être un code secret. On a pas 2 ans devant nous à attendre le code, on va donc le trouver !

**Expected:** ./bank-simulator
[BANK-SIMULATOR]
Bienvenue dans le simulateur bancaire ultime !

Voici les etapes :
1. Rendez-vous en physique (9h45-10h12 le mardi).
2. Completez le dossier (bonne chance pour
   comprendre les formulaires).
3. Retournez voir votre conseiller
   (si vous le retrouvez).
4. Ce n'etait pas le bon dossier,
   mais on vous l'avait dit, non ? Recommencez
5. Payez les frais de dossier (x2).
6. Une lettre devrait arriver d'ici 1-2 ans
   (ou pas).
7. Ouvrez-la, un code vous est peut-etre donne
   (si la poste ne l'a pas egare).
8. Saisissez le code ci-dessous pour acceder a
   l'ultime verite.

SAISIR LE CODE >

### exfiltration: Extraction des chaînes de caractères

L'outil strings nous permet de récupérer les chaînes de caractères présentes dans le binaire : Résultat pertinent : Nous remarquons plusieurs éléments intéressants : Le message de succès « Bravo, vous avez triomphé de la bureaucratie ! » Le message d'échec « Mauvais code ! Un formulaire supplémentaire vous sera envoyé. » Le flag : <REDACTED_FLAG>, bien que coupé par des caractères H et des sauts de ligne inhabituels.

```bash
strings bank-simulator
```

**Expected:** Bravo, vH
ous avezH
 triomphH
e de la H
bureaucrH
atie !  H
Mauvais H
code ! UH
n formulH
aire supH
plementaH
ire vousH
<REDACTED_FLAG>

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `reverse/bank-simulator/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/bank-simulator/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
