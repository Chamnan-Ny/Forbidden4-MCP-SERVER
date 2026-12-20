# The Fall of Memento : Q1 · Under Seal (200 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-97C9B07E3C06B523`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: memento/01-under-seal.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/memento/01-under-seal.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Le flag est dans scelle-P7.enc (clé USB chiffrée, 64 octets OpenSSL salted). La clé de déchiffrement est cachée dans le code-barres PDF417 de la carte d'embarquement (exhibit-A.png) : Flag : <REDACTED_FLAG>

## Concept

Le flag est dans scelle-P7.enc (clé USB chiffrée, 64 octets OpenSSL salted). La clé de déchiffrement est cachée dans le code-barres PDF417 de la carte d'embarquement (exhibit-A.png) : Flag : <REDACTED_FLAG>

## Objective

Reproduce the documented solution for The Fall of Memento : Q1 · Under Seal (200 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TL;DR
- Dump des pièces
- Décodage du PDF417
- Décodage du PDF417 (command 2)

## Tools

python, openssl

## Phases

### analysis: TL;DR

Le flag est dans scelle-P7.enc (clé USB chiffrée, 64 octets OpenSSL salted). La clé de déchiffrement est cachée dans le code-barres PDF417 de la carte d'embarquement (exhibit-A.png) : Flag : <REDACTED_FLAG>

**Expected:** KEY 6a897fb46ce9efe09e4a24c3

### exfiltration: Dump des pièces

Le portail expose un data.js + 9 assets (exhibit-A..I). Le fichier chiffré :

Documented artifact:
scelle-P7.enc (64 B)  =  Salted__ (8) | salt (8) | ciphertext (48)

### analysis: Décodage du PDF417

Les outils zbar ne gèrent pas PDF417. pdf417decoder oui : Sortie : Deux choses : La 3e étape cachée : KA 0088 KVX → KDR jour 137 (le charter, conforme au post-it « charter KA0.. pas la ligne »). La clé : 6a897fb46ce9efe09e4a24c3 (24 hex → 12 octets).

```python
from PIL import Image
from pdf417decoder import PDF417Decoder

im = Image.open("exhibit-A.png").convert("RGB")
d = PDF417Decoder(im)
d.decode()
print(d.barcode_data_index_to_string(0))
```

### analysis: Décodage du PDF417 (command 2)

Les outils zbar ne gèrent pas PDF417. pdf417decoder oui : Sortie : Deux choses : La 3e étape cachée : KA 0088 KVX → KDR jour 137 (le charter, conforme au post-it « charter KA0.. pas la ligne »). La clé : 6a897fb46ce9efe09e4a24c3 (24 hex → 12 octets).

Documented artifact:
M3MERTENS/HENRI       EQR4T9Z VLDKTYVA 0117 137J003A0042 01A>6 UPG WL
PAX REF VARGA   QR4T9Z KTYKVXVA 0231 137J011C0043 01A>6 BAG 1PC/23 SEQ ACCEPTED
QR4T9Z KVXKDRKA 0088 137Y014C0044 043>6 RBK KVX>KDR KA088/137
OPR KALAIR // KEY 6a897fb46ce9efe09e4a24c3

### analysis: Déchiffrement du scellé

Les 24 hex servent de passphrase pour OpenSSL (pas de clé brute) :

```bash
openssl enc -aes-256-cbc -d -pbkdf2 -pass pass:6a897fb46ce9efe09e4a24c3 \
            -in scelle-P7.enc -out flag.txt
cat flag.txt
```

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `memento/01-under-seal.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/memento/01-under-seal.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
