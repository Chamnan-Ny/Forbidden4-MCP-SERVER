# HARMATTAN : Operation BATMAN (500 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8752F174A6D2B0C7`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: harmattan/01-operation-batman.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/harmattan/01-operation-batman.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Le portail est une SPA Vanilla JS dont toutes les données sont dans data.js. Les questions sont validées via POST /api/check et le flag se récupère via POST /api/submit une fois le seuil atteint (440/490 pts). Flag : <REDACTED_FLAG> (unique à chaque session).

## Concept

Le portail est une SPA Vanilla JS dont toutes les données sont dans data.js. Les questions sont validées via POST /api/check et le flag se récupère via POST /api/submit une fois le seuil atteint (440/490 pts). Flag : <REDACTED_FLAG> (unique à chaque session).

## Objective

Reproduce the documented solution for HARMATTAN : Operation BATMAN (500 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Reconnaissance
- 1. Reconnaissance (command 2)
- 4. Les 3 puzzles
- 5. Submit

## Tools

curl, python

## Phases

### recon: 1. Reconnaissance

Dans app.js : Dans data.js les 28 questions (QS) et 3 puzzles (PZ).

```bash
curl http://172.28.X.2:8080/data.js -o data.js
curl http://172.28.X.2:8080/app.js  -o app.js
```

### recon: 1. Reconnaissance (command 2)

Dans app.js : Dans data.js les 28 questions (QS) et 3 puzzles (PZ).

```js
xhr.open('POST', '/api/check');
xhr.send(JSON.stringify({id: id, answer: a}));
...
xhr.open('POST', '/api/submit');
xhr.send(JSON.stringify({answers, solved, puzzles}));
```

### analysis: 4. Les 3 puzzles

Format du JSON attendu : {"route": {"0":0,"1":1,...}, "argent": {...}, "visages": {...}} Ces indices correspondent à l'ordre canonique des chips défini dans PZ → chaque slot k reçoit la chip d'index k (pour les deux premiers), et le mix 3-par-3 pour visages.

Documented artifact:
{
  "route":   {"0":0, "1":1, "2":2, "3":3, "4":4, "5":5, "6":6, "7":7},
  "argent":  {"0":0, "1":1, "2":2, "3":3, "4":4, "5":5, "6":6, "7":7},
  "visages": {"0":0, "1":3, "2":6, "3":1, "4":4, "5":7, "6":2, "7":5, "8":8}
}

### analysis: 5. Submit

Seuil : 440 pts. Tant que tu totalises ≥ 440 avec les Q réussies + puzzles × 30, tu obtiens le flag.

```python
r = requests.post(f"{B}/api/submit", json={
    "answers": answers,
    "solved": {str(k): True for k in answers},
    "puzzles": puzzles
}).json()
# → {"score": 440, "threshold": 440, "flag": "HLB2026{...}"}
```

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `harmattan/01-operation-batman.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/harmattan/01-operation-batman.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
