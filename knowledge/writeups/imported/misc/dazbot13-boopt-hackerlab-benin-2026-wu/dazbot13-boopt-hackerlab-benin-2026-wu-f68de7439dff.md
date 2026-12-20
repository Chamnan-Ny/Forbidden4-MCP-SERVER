# FBI Valdoria : Q11 · Deep Archive (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9BF87CF73964F94`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: fbi-ad/11-deep-archive.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/fbi-ad/11-deep-archive.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Chaîne Constrained Delegation (S4U) classique : svc_mssql a msDS-AllowedToDelegateTo: cifs/FS01 + TRUSTED_TO_AUTH_FOR_DELEGATION (UAC 0x1010200). Avec son hash NT, on usurpe Administrator via S4U2Self + S4U2Proxy et on lit le share SQL-Delegated. Flag : <REDACTED_FLAG>

## Concept

Chaîne Constrained Delegation (S4U) classique : svc_mssql a msDS-AllowedToDelegateTo: cifs/FS01 + TRUSTED_TO_AUTH_FOR_DELEGATION (UAC 0x1010200). Avec son hash NT, on usurpe Administrator via S4U2Self + S4U2Proxy et on lit le share SQL-Delegated. Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for FBI Valdoria : Q11 · Deep Archive (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Accès à FS01

## Tools

smbclient

## Phases

### analysis: Accès à FS01

Le partage SQL-Delegated contient le flag et d'autres credentials (dont svc_web, utile pour Q12).

```bash
export KRB5CCNAME=Administrator@cifs_FS01.valdoria.fbi.lab@VALDORIA.FBI.LAB.ccache
smbclient.py -k -no-pass FS01.valdoria.fbi.lab
shares
use SQL-Delegated
ls
```

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `fbi-ad/11-deep-archive.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/fbi-ad/11-deep-archive.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
