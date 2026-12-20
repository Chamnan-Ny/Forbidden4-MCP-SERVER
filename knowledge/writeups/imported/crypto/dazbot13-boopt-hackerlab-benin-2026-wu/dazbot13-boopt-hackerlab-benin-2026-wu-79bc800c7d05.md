# Sail Away : Q3 · Welcome to the Machine (100 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B294825E321E6597`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: sail-away/03-welcome.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/sail-away/03-welcome.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Le portail de diagnostic exporte la config du contrôleur non authentifié. Le mot de passe de l'opérateur est chiffré en AES-256-CBC avec le serial du device comme clé. Login → le flag est dans /api/state. Flag : <REDACTED_FLAG>

## Concept

Le portail de diagnostic exporte la config du contrôleur non authentifié. Le mot de passe de l'opérateur est chiffré en AES-256-CBC avec le serial du device comme clé. Login → le flag est dans /api/state. Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Sail Away : Q3 · Welcome to the Machine (100 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Export de config
- Déchiffrement
- Login et lecture d'état
- Login et lecture d'état (command 2)

## Tools

curl, python, pycryptodome

## Phases

### analysis: Export de config

Le bouton *Diagnostics / Maintenance* appelle /api/diag/export, sans auth : Le serial fait 32 caractères ASCII = 32 octets = taille d'une clé AES-256.

**Expected:** ; LockCtl device configuration export
[device]
model      = LockCtl-3200
firmware   = 3.2
serial     = 7K3MLCX320A1F9E2D4B6C8A0E3F1B7D2
modbus     = tcp/502

[auth]
realm      = operator
username   = oper
cipher     = aes-256-cbc
secret     = <REDACTED_SECRET>

### analysis: Déchiffrement

Le secret base64 fait 32 octets = IV (16) + ciphertext (16) :

```python
import base64
from Crypto.Cipher import AES

SERIAL = b"7K3MLCX320A1F9E2D4B6C8A0E3F1B7D2"
blob = base64.b64decode("nxxCp+CzXWZIqgwX3pLzsXFTVvfL4Il0d++hTKCHO/w=")
pt = AES.new(SERIAL, AES.MODE_CBC, blob[:16]).decrypt(blob[16:])
print(pt)
# b'C1tadel-L0ck!\x03\x03\x03'  → "C1tadel-L0ck!"
```

### analysis: Login et lecture d'état

Réponse :

```bash
curl -c cookies -X POST http://172.28.X.2:8080/api/login \
     -H "Content-Type: application/json" \
     -d '{"u":"oper","p":"C1tadel-L0ck!"}'

curl -b cookies http://172.28.X.2:8080/api/state
```

### analysis: Login et lecture d'état (command 2)

Réponse :

Documented artifact:
{
  "firmware": "LockCtl v3.2 · build <REDACTED_FLAG>",
  "online": false,
  "user": "oper"
}

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `sail-away/03-welcome.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/sail-away/03-welcome.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
