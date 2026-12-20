# Nightline-99 solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C682B10B65414903`
> Repository: acisoru/NSK-CTF-2026
> Original path: admin/nightline99/solve/solution.md
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/admin/nightline99/solve/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

На бастионе подняты четыре процесса под supervisord: sshd bus assembler guardian Флаг лежит за локальным guardian на 127.0.0.1:18080/flag, но он отвечает только когда: 1. assembler смог собрать правильный token в /run/alice/token 2. guardian видит правильный relay certificate Сам флаг хранится root-only и не читается пользователем operator напрямую. Участнику выдан только ограниченный maintenance sudo.

## Concept

На бастионе подняты четыре процесса под supervisord: sshd bus assembler guardian Флаг лежит за локальным guardian на 127.0.0.1:18080/flag, но он отвечает только когда: 1. assembler смог собрать правильный token в /run/alice/token 2. guardian видит правильный relay certificate Сам флаг хранится root-only и не читается пользователем operator напрямую. Участнику выдан только ограниченный maintenance sudo.

## Objective

Reproduce the documented solution for Nightline-99 solve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Intended fix
- Intended fix (command 2)

## Tools

curl

## Phases

### analysis: Intended fix

Сначала полезно посмотреть: Дальше intended fix: После исправления guardian отвечает JSON с флагом.

```bash
sudo -l
sudo supervisorctl status
tail -n 50 /var/log/alice/assembler.log
tail -n 50 /var/log/alice/guardian.log
lab-notes
```

### analysis: Intended fix (command 2)

Сначала полезно посмотреть: Дальше intended fix: После исправления guardian отвечает JSON с флагом.

```bash
sudoedit /etc/alice/assembler.toml
# исправить port на 19001
# исправить cluster_id на relay.fade.2191

sudo /usr/local/sbin/nightline-maint link-state 2191
sudo /usr/local/sbin/nightline-maint link-cert 7
sudo /usr/local/sbin/nightline-maint repair-run

sudo supervisorctl restart assembler
sudo supervisorctl restart guardian
curl http://127.0.0.1:18080/health
curl http://127.0.0.1:18080/flag
```

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `admin/nightline99/solve/solution.md`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/admin/nightline99/solve/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
