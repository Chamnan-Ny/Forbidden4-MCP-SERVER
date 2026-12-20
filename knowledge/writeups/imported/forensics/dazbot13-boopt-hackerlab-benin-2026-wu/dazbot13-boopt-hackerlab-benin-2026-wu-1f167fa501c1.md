# Forensic Recovery : Forensics · Git dangling commits + GPG

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ECDEA6477C3E9FCF`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: forensics/forensic-recovery.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/forensics/forensic-recovery.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Une archive de poste opérateur contient un dépôt git avec des commits pendants. L'un d'eux expose un .env avec une passphrase GPG. L'autre commit pendant contient op-briefing.gpg, déchiffrable avec cette passphrase.

## Concept

Une archive de poste opérateur contient un dépôt git avec des commits pendants. L'un d'eux expose un .env avec une passphrase GPG. L'autre commit pendant contient op-briefing.gpg, déchiffrable avec cette passphrase.

## Objective

Reproduce the documented solution for Forensic Recovery : Forensics · Git dangling commits + GPG and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Commits pendants
- Commits pendants (command 2)
- Commits pendants (command 3)

## Tools

git

## Phases

### analysis: Commits pendants

Deux commits dangling apparaissent : 16a1bec9 : suppression d'un fichier .env contenant GPG_PASSPHRASE=Borealis-Kaltyr-2026! et un faux flag orienté Valdoria (leurre narratif). 040693ab : ajout de op-briefing.gpg. Le document déchiffré contient un AUTH_TOKEN et le flag :

```bash
git fsck --lost-found
```

### analysis: Commits pendants (command 2)

Deux commits dangling apparaissent : 16a1bec9 : suppression d'un fichier .env contenant GPG_PASSPHRASE=Borealis-Kaltyr-2026! et un faux flag orienté Valdoria (leurre narratif). 040693ab : ajout de op-briefing.gpg. Le document déchiffré contient un AUTH_TOKEN et le flag :

```bash
git show 040693ab:op-briefing.gpg > op-briefing.gpg
gpg --batch --passphrase 'Borealis-Kaltyr-2026!' -d op-briefing.gpg
```

### analysis: Commits pendants (command 3)

Deux commits dangling apparaissent : 16a1bec9 : suppression d'un fichier .env contenant GPG_PASSPHRASE=Borealis-Kaltyr-2026! et un faux flag orienté Valdoria (leurre narratif). 040693ab : ajout de op-briefing.gpg. Le document déchiffré contient un AUTH_TOKEN et le flag :

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `forensics/forensic-recovery.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/forensics/forensic-recovery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
