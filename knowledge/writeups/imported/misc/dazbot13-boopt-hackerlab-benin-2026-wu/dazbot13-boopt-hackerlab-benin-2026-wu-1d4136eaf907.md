# Inside Job : Q3 · Table convoy route en base64

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17EB28EC601B0815`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: misc/inside-job3.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/misc/inside-job3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

L'API vault expose un asset véhicule VDC-FBL-0847 dont les métadonnées indiquent une table SQL interne convoy_route. Un SELECT sur cette table depuis le Postgres vault révèle un waypoint avec un payload base64 contenant le flag.

## Concept

L'API vault expose un asset véhicule VDC-FBL-0847 dont les métadonnées indiquent une table SQL interne convoy_route. Un SELECT sur cette table depuis le Postgres vault révèle un waypoint avec un payload base64 contenant le flag.

## Objective

Reproduce the documented solution for Inside Job : Q3 · Table convoy route en base64 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Contexte
- Contexte (command 2)
- Requête SQL
- Requête SQL (command 2)

## Tools

curl

## Phases

### analysis: Contexte

Depuis le shell RCE www-data (Q1), on a accès au Postgres vdc_vault avec les credentials de wp-config.php. L'API vault expose /api/assets pour lister les actifs avec un JWT Bearer admin. L'asset VDC-FBL-0847 (id=4) a dans ses métadonnées : L'endpoint /api/fleet/4/location retourne uniquement la position actuelle au garage, pas l'itinéraire complet.

```bash
curl -H "Authorization: Bearer " http://vault:5000/api/assets
```

### analysis: Contexte (command 2)

Depuis le shell RCE www-data (Q1), on a accès au Postgres vdc_vault avec les credentials de wp-config.php. L'API vault expose /api/assets pour lister les actifs avec un JWT Bearer admin. L'asset VDC-FBL-0847 (id=4) a dans ses métadonnées : L'endpoint /api/fleet/4/location retourne uniquement la position actuelle au garage, pas l'itinéraire complet.

Documented artifact:
{
  "route_table": "convoy_route (SQL interne)",
  "transport": "Siege -> Datacenter Valmere"
}

### analysis: Requête SQL

L'itinéraire complet : Le waypoint seq=5 a un champ supplémentaire payload_b64 :

Documented artifact:
SELECT * FROM convoy_route WHERE vehicle_id=4 ORDER BY seq;

### analysis: Requête SQL (command 2)

L'itinéraire complet : Le waypoint seq=5 a un champ supplémentaire payload_b64 :

Documented artifact:
SExCMjAyNntjMG52MDFfZmJsMDg0N18xbnQzcmMzcHRfYTNmOTFjfQ==

### analysis: Requête SQL (command 3)

L'itinéraire complet : Le waypoint seq=5 a un champ supplémentaire payload_b64 :

```bash
echo "SExCMjAyNntjMG52MDFfZmJsMDg0N18xbnQzcmMzcHRfYTNmOTFjfQ==" | base64 -d
# <REDACTED_FLAG>
```

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `misc/inside-job3.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/misc/inside-job3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
