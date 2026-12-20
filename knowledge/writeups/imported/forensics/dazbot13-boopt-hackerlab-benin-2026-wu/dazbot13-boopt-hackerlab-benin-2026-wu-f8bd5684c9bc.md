# CashCache : Forensics · ATO WordPress → JWT vault → PJL imprimante

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-634A4411E51B968C`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: forensics/cashcache.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/forensics/cashcache.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

L'ATO sur d.admin (CVE-2026-9273) donne un shell RCE. Depuis ce shell, on récupère un Bearer JWT dans la config WordPress qui permet d'interroger l'API vault interne. La copie numérique du document est supprimée, mais une copie physique existe dans le spool de l'imprimante réseau. PJL FSUPLOAD permet de lire le fichier .prn directement.

## Concept

L'ATO sur d.admin (CVE-2026-9273) donne un shell RCE. Depuis ce shell, on récupère un Bearer JWT dans la config WordPress qui permet d'interroger l'API vault interne. La copie numérique du document est supprimée, mais une copie physique existe dans le spool de l'imprimante réseau. PJL FSUPLOAD permet de lire le fichier .prn directement.

## Objective

Reproduce the documented solution for CashCache : Forensics · ATO WordPress → JWT vault → PJL imprimante and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Chaîne d'exploitation
- Chaîne d'exploitation (command 2)
- Chaîne d'exploitation (command 3)

## Tools

curl, docker

## Phases

### exploitation: Chaîne d'exploitation

1. ATO et RCE Même CVE-2026-9273 que Q1. Une fois d.admin compromis, on dépose le mu-plugin zz-shell.php pour un RCE persistant en tant que www-data. 2. JWT Bearer La page admin "Coffre Numérique" (/wp-admin/admin.php?page=vdc-vault) affiche un token Bearer dans son source HTML : 3. API vault Le document id=1 (OP-JANUS-financements-2026.pdf) a le statut deleted. L'API le retourne quand même en tant qu'admin, mais son content indique "copie numérique supprimée". La note du document mentionne une

```bash
curl -H "Authorization: Bearer " http://vault:5000/api/documents
```

**Expected:** eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyb2xlIjoiYWRtaW4iLCJzdWIiOiJ2ZGMtaW50ZWdyYXRpb24ifQ.tIIjDIS60YFAFuMbUkvLZmopHcgOq2eq3hPJ4zPV2Vs

### exploitation: Chaîne d'exploitation (command 2)

1. ATO et RCE Même CVE-2026-9273 que Q1. Une fois d.admin compromis, on dépose le mu-plugin zz-shell.php pour un RCE persistant en tant que www-data. 2. JWT Bearer La page admin "Coffre Numérique" (/wp-admin/admin.php?page=vdc-vault) affiche un token Bearer dans son source HTML : 3. API vault Le document id=1 (OP-JANUS-financements-2026.pdf) a le statut deleted. L'API le retourne quand même en tant qu'admin, mais son content indique "copie numérique supprimée". La note du document mentionne une

Documented artifact:
@PJL FSDIRLIST NAME="0:/saveDevice/SavedJobs/KeepJob"

**Expected:** eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyb2xlIjoiYWRtaW4iLCJzdWIiOiJ2ZGMtaW50ZWdyYXRpb24ifQ.tIIjDIS60YFAFuMbUkvLZmopHcgOq2eq3hPJ4zPV2Vs

### exploitation: Chaîne d'exploitation (command 3)

1. ATO et RCE Même CVE-2026-9273 que Q1. Une fois d.admin compromis, on dépose le mu-plugin zz-shell.php pour un RCE persistant en tant que www-data. 2. JWT Bearer La page admin "Coffre Numérique" (/wp-admin/admin.php?page=vdc-vault) affiche un token Bearer dans son source HTML : 3. API vault Le document id=1 (OP-JANUS-financements-2026.pdf) a le statut deleted. L'API le retourne quand même en tant qu'admin, mais son content indique "copie numérique supprimée". La note du document mentionne une

Documented artifact:
@PJL FSUPLOAD NAME="0:/saveDevice/SavedJobs/KeepJob/OP-JANUS-financements-2026.prn" OFFSET=0 SIZE=677

**Expected:** eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJyb2xlIjoiYWRtaW4iLCJzdWIiOiJ2ZGMtaW50ZWdyYXRpb24ifQ.tIIjDIS60YFAFuMbUkvLZmopHcgOq2eq3hPJ4zPV2Vs

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `forensics/cashcache.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/forensics/cashcache.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
