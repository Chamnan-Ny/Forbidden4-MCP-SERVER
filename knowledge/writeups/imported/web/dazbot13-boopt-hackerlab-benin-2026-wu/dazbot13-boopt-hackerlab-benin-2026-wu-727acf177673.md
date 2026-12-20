# Stay Behind : Web · AWS IAM Persistence

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84DF2066C469009E`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: web/stay_behind.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/web/stay_behind.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Un bucket S3 public expose des credentials AWS. Avec ces creds on remonte jusqu'à un rôle Lambda, on y insère une trust policy wildcard qui survit au sweep IR, puis on ré-assume ce rôle après le nettoyage pour lire le canary dans S3.

## Concept

Un bucket S3 public expose des credentials AWS. Avec ces creds on remonte jusqu'à un rôle Lambda, on y insère une trust policy wildcard qui survit au sweep IR, puis on ré-assume ce rôle après le nettoyage pour lire le canary dans S3.

## Objective

Reproduce the documented solution for Stay Behind : Web · AWS IAM Persistence and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Pivot vers la persistance
- Post-IR

## Phases

### recon: Reconnaissance

Le service expose un bucket campaign-backup.zip en accès public. L'archive contient des credentials AWS en clair : Ces credentials appartiennent à svc-campaign-ingest. Une énumération IAM montre qu'il peut invoquer la Lambda campaign-scheduler et en modifier le code (UpdateFunctionCode). En remontant les droits attachés au rôle d'exécution campaign-scheduler-exec, on constate qu'il peut également appeler UpdateAssumeRolePolicy.

Documented artifact:
AWS_ACCESS_KEY_ID=AKIA...
AWS_SECRET_ACCESS_KEY=...

### lateral_movement: Pivot vers la persistance

La plateforme expose un endpoint POST /_ctf/run-ir qui simule un Incident Response : il révoque les identités créées depuis T0, supprime les utilisateurs IAM, les clés, et modifie le code Lambda. Ce que le sweep ne touche pas : les trust policies des rôles existants. Avant de déclencher l'IR, on modifie la trust policy de campaign-scheduler-exec pour autoriser n'importe quel principal AWS :

Documented artifact:
{
  "Effect": "Allow",
  "Principal": {"AWS": "*"},
  "Action": "sts:AssumeRole"
}

### analysis: Post-IR

Une fois le sweep déclenché via POST /_ctf/run-ir, toutes les clés d'avant sont mortes. On ouvre une nouvelle session STS sans credentials préalables (AssumeRole sur le rôle désormais ouvert), et on accède à s3://vdc-coord-audit/flag.canary :

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `web/stay_behind.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/web/stay_behind.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
