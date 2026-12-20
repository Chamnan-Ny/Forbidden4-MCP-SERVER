# The Fall of JANUS : Q2 · The Trojan Horse (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96B18BC4CE003E91`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: janus/02-trojan-horse.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/02-trojan-horse.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Déchiffrement en masse des artefacts ransomware → Apache access.log → corrélation avec les sessions /connexion du portail. Flag : <REDACTED_FLAG>

## Concept

Déchiffrement en masse des artefacts ransomware → Apache access.log → corrélation avec les sessions /connexion du portail. Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for The Fall of JANUS : Q2 · The Trojan Horse (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Déchiffrement des logs
- Analyse du webshell
- Corrélation access log

## Tools

python

## Phases

### analysis: Déchiffrement des logs

Avec la clé maître dérivée en Q1 (f5d5ea867ed402236e78e156ddf1468d), on déchiffre les artefacts clés :

```bash
python3 decrypt.py C/xampp/htdocs/uploads/allmatter.php.enc \
                   C/xampp/apache/logs/access.log.txt.enc \
                   C/xampp/htdocs/index.php.enc
```

### exploitation: Analyse du webshell

allmatter.php (5682 octets) est un webshell PHP minimaliste avec : écran de login protégé par MD5 : d490fcf74fd30358ebc9d7591c820b27 shell interactif shell_exec($_POST['c']) actions rapides : net user svc_backup P@ssw0rd!2026 /add, activation RDP… Le double-extension classique a été utilisé pour bypasser le filtre upload :

**Expected:** GET /uploads/allmatter.php.pdf HTTP/1.1 200 5682

### analysis: Corrélation access log

L'application (index.php) route POST /connexion → 302 /tableau-de-bord quand le login réussit (le fail redirige vers /). Script de reconstitution de sessions : Deux sessions attaquant visibles : Le fichier exploité (celui qui sert pour la post-expl) est bien allmatter.php. La timestamp du flag est celle du dernier 302 /connexion côté attaquant (horodatage Apache tel-quel, +01 CET sur le serveur).

```python
import re
pat = re.compile(r'^(\d+\.\d+\.\d+\.\d+) - - \[([^\]]+)\] "(\w+) (\S+)')
sessions = {}
for line in open("access.log.txt"):
    m = pat.match(line)
    if not m: continue
    ip, ts, method, path = m.groups()
    if path == "/connexion" and method == "POST":
        sessions[ip] = ts
    elif path == "/tableau-de-bord" and method == "GET" and ip in sessions:
        print(f"OK  {ip}  {sessions.pop(ip)}")
```

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `janus/02-trojan-horse.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/janus/02-trojan-horse.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
