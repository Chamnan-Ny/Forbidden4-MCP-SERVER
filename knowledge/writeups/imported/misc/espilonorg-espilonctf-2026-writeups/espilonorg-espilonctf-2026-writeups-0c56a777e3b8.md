# Let's All Hate UART — Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7090D10A908492EF`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Lets_All_Hate_UART/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Lets_All_Hate_UART/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Ce challenge simule l'interface UART d'un module de thérapie WIRED-MED (ESP32). Le joueur doit progresser à travers 4 couches de discovery pour extraire le flag depuis la NVS du device.

## Concept

Ce challenge simule l'interface UART d'un module de thérapie WIRED-MED (ESP32). Le joueur doit progresser à travers 4 couches de discovery pour extraire le flag depuis la NVS du device.

## Objective

Reproduce the documented solution for Let's All Hate UART — Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Étape 1 — Connexion UART
- Étape 3 — Extraction du token debug depuis la RAM
- Étape 4 — Authentification debug
- Étape 5 — Exploration NVS

## Tools

netcat, python

## Phases

### analysis: Étape 1 — Connexion UART

Ouvrir deux terminaux : Le boot sequence ESP32 s'affiche sur TX. Lire attentivement — il contient des infos cruciales.

```bash
# Terminal 1 : TX (lecture seule)
nc  1111

# Terminal 2 : RX (écriture seule)
nc  2222
```

### exfiltration: Étape 3 — Extraction du token debug depuis la RAM

La commande mem read fonctionne SANS authentification pour la plage DRAM publique 0x3FFB0000-0x3FFB1000. Résultat : La partie ASCII aux offsets 0x810-0x830 contient du base64 : dGgzcmFweV9tMGR1bGU9

```python
import base64
base64.b64decode("dGgzcmFweV9tMGR1bGU9")
# b'th3rapy_m0dule='
```

**Expected:** mem read 0x3FFB0800 48
...
3FFB0800: 57 49 52 45 44 2D 4D 45  44 00 00 00 00 00 00 00  |WIRED-MED.......|
3FFB0810: 64 47 68 33 63 6D 46 77  65 56 39 74 4D 47 52 31  |dGgzcmFweV9tMGR1|
3FFB0820: 62 47 55 39 00 00 00 00  00 00 00 00 00 00 00 00  |bGU9............|

### analysis: Étape 4 — Authentification debug

→ "DEBUG MODE ENABLED. Extended commands unlocked."

Documented artifact:
debug auth th3rapy_m0dule=

### analysis: Étape 5 — Exploration NVS

Affiche les entrées NVS dont crypto_flag (blob, 34 bytes). Retourne un hexdump du flag chiffré.

**Expected:** nvs list
...
nvs read crypto_flag

### analysis: Étape 6 — Déchiffrement XOR

Le blob est XOR'd avec la clé cyclique WIRED (5 bytes). Indice : le flag commence par ESPILON{ — en XOR avec les premiers bytes du blob, on peut retrouver la clé.

```python
encrypted = bytes.fromhex("...")  # hex du nvs read
key = b"WIRED"
flag = bytes(b ^ key[i % len(key)] for i, b in enumerate(encrypted))
print(flag.decode())
# <REDACTED_FLAG>
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Lets_All_Hate_UART/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Lets_All_Hate_UART/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
