# LAIN Br34kC0r3 V2 — Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31BFCEED03C2FC31`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Lain_Br34kC0r3_V2/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Lain_Br34kC0r3_V2/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Ce challenge fournit un dump flash complet d'un ESP32 (bootloader + partition table + NVS + firmware applicatif). Le joueur doit extraire le firmware, le reverse engineer pour trouver les clés AES-256-CBC, puis déchiffrer le flag stocké dans la NVS.

## Concept

Ce challenge fournit un dump flash complet d'un ESP32 (bootloader + partition table + NVS + firmware applicatif). Le joueur doit extraire le firmware, le reverse engineer pour trouver les clés AES-256-CBC, puis déchiffrer le flag stocké dans la NVS.

## Objective

Reproduce the documented solution for LAIN Br34kC0r3 V2 — Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Étape 1 — Récupérer le dump flash
- Étape 1 — Récupérer le dump flash (command 2)
- Étape 2 — Analyse du dump flash
- Étape 2 — Analyse du dump flash (command 2)

## Tools

netcat, python, strings, file, binwalk, ghidra, pycryptodome

## Phases

### exfiltration: Étape 1 — Récupérer le dump flash

Le dump est envoyé en base64. Extraire et décoder :

```bash
# Terminal 1 : TX (lecture)
nc  1111 | tee flash_output.txt

# Terminal 2 : RX (écriture)
echo "dump_flash" | nc  2222
```

### exfiltration: Étape 1 — Récupérer le dump flash (command 2)

Le dump est envoyé en base64. Extraire et décoder :

```python
import base64

with open("flash_output.txt") as f:
    lines = f.readlines()

# Extract base64 lines between markers
b64_data = ""
capture = False
for line in lines:
    if "BEGIN FLASH DUMP" in line:
        capture = True
        continue
    if "END FLASH DUMP" in line:
        break
    if capture:
        b64_data += line.strip()

flash = base64.b64decode(b64_data)
with open("flash_dump.bin", "wb") as f:
    f.write(flash)
```

### analysis: Étape 2 — Analyse du dump flash

Structure identifiée :

```bash
# Identifier les composants
binwalk flash_dump.bin

# Ou utiliser esptool
esptool.py image_info --version 2 flash_dump.bin
```

### analysis: Étape 2 — Analyse du dump flash (command 2)

Structure identifiée :

Documented artifact:
0x0000  Padding (0xFF)
0x1000  ESP32 bootloader (magic 0xE9)
0x8000  Partition table
0x9000  NVS partition (24 KiB)
0xF000  PHY init data
0x10000 Application firmware (magic 0xE9)

### analysis: Méthode rapide : strings

Résultats attendus :

```bash
strings -n 10 app_firmware.bin | grep -i "key\|aes\|iv\|wired\|therapy"
```

**Expected:** W1R3D_M3D_TH3R4PY_K3Y_2024_L41N!    # AES-256 key (32 bytes)
L41N_WIRED_IV_01                      # AES IV (16 bytes)
WIRED-MED Therapy Module

### analysis: Option B : Parser la NVS

Chercher l'entrée : namespace wired_med, key encrypted_flag, type blob

```bash
# Extraire la partition NVS
dd if=flash_dump.bin of=nvs_dump.bin bs=1 skip=$((0x9000)) count=$((0x6000))

# Utiliser nvs_tool.py de ESP-IDF (si disponible)
python3 $IDF_PATH/components/nvs_flash/nvs_partition_tool/nvs_tool.py --dump nvs_dump.bin
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Lain_Br34kC0r3_V2/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Lain_Br34kC0r3_V2/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
