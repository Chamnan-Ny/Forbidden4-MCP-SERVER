# Subject File : Q · SMB share caché Recon-Data

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D470F30CD431BCF`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: ad/subject-file.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/ad/subject-file.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Le domaine valdoria.fbi.lab expose plusieurs partages SMB. Deux sont des leurres. Le vrai flag est dans Recon-Data, un partage non listé accessible uniquement par svc_web.

## Concept

Le domaine valdoria.fbi.lab expose plusieurs partages SMB. Deux sont des leurres. Le vrai flag est dans Recon-Data, un partage non listé accessible uniquement par svc_web.

## Objective

Reproduce the documented solution for Subject File : Q · SMB share caché Recon-Data and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconnaissance
- Share caché
- Share caché (command 2)

## Tools

file, smbclient

## Phases

### recon: Reconnaissance

Avec les credentials svc_web / W3bSvc!2024@FBI (récupérés dans ad-connector.properties sur le broker), l'énumération SMB donne : Les partages visibles sont IPC$, SYSVOL, NETLOGON, IT-Share et classified. Deux pièges : IT-Share contient flag-i26.txt : flag rejeté par la plateforme (leurre). classified : ACCESS_DENIED pour tous les comptes testés (svc_web, svc_mssql, svc_certsvc).

```bash
netexec smb  -u svc_web -p 'W3bSvc!2024@FBI' --shares
```

### analysis: Share caché

La plateforme indique dans son hint que le partage recherché porte un nom lié à la reconnaissance. Recon-Data n'apparaît pas dans l'énumération standard car il est marqué browseable = no dans la config Samba. Le partage répond avec un accès en lecture. Il contient tims_profile.txt et ad_security_audit.txt. tims_profile.txt contient le flag : ad_security_audit.txt contient en bonus les hashes NTLM de svc_mssql, svc_backup, svc_web et svc_certsvc, utiles pour les questions suivantes.

```bash
smbclient //DC/Recon-Data -U 'VALDORIA.FBI.LAB\svc_web%W3bSvc!2024@FBI'
```

### analysis: Share caché (command 2)

La plateforme indique dans son hint que le partage recherché porte un nom lié à la reconnaissance. Recon-Data n'apparaît pas dans l'énumération standard car il est marqué browseable = no dans la config Samba. Le partage répond avec un accès en lecture. Il contient tims_profile.txt et ad_security_audit.txt. tims_profile.txt contient le flag : ad_security_audit.txt contient en bonus les hashes NTLM de svc_mssql, svc_backup, svc_web et svc_certsvc, utiles pour les questions suivantes.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `ad/subject-file.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/ad/subject-file.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
