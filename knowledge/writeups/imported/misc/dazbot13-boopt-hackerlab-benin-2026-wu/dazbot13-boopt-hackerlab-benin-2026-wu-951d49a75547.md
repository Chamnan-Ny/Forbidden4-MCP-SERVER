# The Fall of JANUS : Q3 · New Blood (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FBC9AFD85F2F8AD`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: janus/03-new-blood.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/03-new-blood.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Le compte backup est créé par l'attaquant via le webshell. SAM et le log TerminalServices-LocalSessionManager donnent les timestamps. Flag : <REDACTED_FLAG>

## Concept

Le compte backup est créé par l'attaquant via le webshell. SAM et le log TerminalServices-LocalSessionManager donnent les timestamps. Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for The Fall of JANUS : Q3 · New Blood (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SAM
- Terminal Services : première session
- Flag

## Tools

python

## Phases

### analysis: SAM

Après déchiffrement de C/Windows/System32/config/SAM.enc, lecture via regipy : RID 000003E9 = backup : pw_last_set = 2026-11-08 16:55:56 UTC → 17:55:56 CET = heure de création last_logon = 2026-11-08 18:47:49 UTC → dernière ouverture, pas la première

```python
from regipy.registry import RegistryHive
h = RegistryHive("SAM")
users = h.get_key(r"\SAM\Domains\Account\Users")
for sk in users.iter_subkeys():
    if sk.name == "Names": continue
    for v in sk.iter_values():
        if v.name == "F":
            pw_last_set = struct.unpack("<Q", v.value[24:32])[0]
            last_logon  = struct.unpack("<Q", v.value[8:16])[0]
            print(sk.name, ft(pw_last_set), ft(last_logon))
```

### analysis: Terminal Services : première session

Pour la première ouverture on relit Microsoft-Windows-TerminalServices-LocalSessionManager%4Operational.evtx (déchiffré) : EID 21 = *Session logon succeeded* → première connexion à 17:21:27 UTC = 18:21:27 CET.

Documented artifact:
EID=21  t=2026-11-08 17:21:27 UTC  user=DESKTOP-DR7GDH8\backup  addr=LOCAL
EID=22  t=2026-11-08 17:21:28 UTC  user=DESKTOP-DR7GDH8\backup  addr=LOCAL

### flag_recovery: Flag

Note timezone : le serveur est en W. Central Africa Standard Time (UTC+1, pas de DST). Les horodatages Windows (SAM, EVTX) sont stockés en UTC, à convertir en local pour matcher la convention utilisée par l'énoncé (déjà en +01:00 dans les logs Apache).

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `janus/03-new-blood.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/03-new-blood.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
