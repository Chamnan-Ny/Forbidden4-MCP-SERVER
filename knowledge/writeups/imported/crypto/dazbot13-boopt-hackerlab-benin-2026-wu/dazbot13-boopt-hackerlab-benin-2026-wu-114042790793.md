# Kiss of Death : Q6 · Papyrus (300 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3524115B10480AAF`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: kiss-of-death/06-papyrus.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/kiss-of-death/06-papyrus.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

beth.png est un fichier polyglotte angecryption à trois étages : 1. Les bits de padding du chunk tEXt (base64 → base32) cachent K1/IV1. 2. AES-128-CBC -nopad sur le fichier entier → un second PNG dont l'IHDR ment sur sa hauteur ; les lignes cachées sous l'image révèlent K3/IV3. 3. Deuxième déchiffrement → un PDF de 19 pages dont la page de garde contient la référence.

## Concept

beth.png est un fichier polyglotte angecryption à trois étages : 1. Les bits de padding du chunk tEXt (base64 → base32) cachent K1/IV1. 2. AES-128-CBC -nopad sur le fichier entier → un second PNG dont l'IHDR ment sur sa hauteur ; les lignes cachées sous l'image révèlent K3/IV3. 3. Deuxième déchiffrement → un PDF de 19 pages dont la page de garde contient la référence.

## Objective

Reproduce the documented solution for Kiss of Death : Q6 · Papyrus (300 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Étape 1 : `K1/IV1` dans les bits de padding
- Étape 1 : `K1/IV1` dans les bits de padding (command 2)
- Étape 2 : déchiffrement global
- Étape 2 : déchiffrement global (command 2)

## Tools

python, openssl

## Phases

### analysis: Étape 1 : `K1/IV1` dans les bits de padding

Analyse initiale de beth.png : PNG valide 760 × 460, ~13,8 Mio. Un chunk privé aaaa de ~13,7 Mio précède IHDR. Chunk tEXt Comment de ~13 ko plein de fragments XX==. Chaque fragment XX== encode un octet. En base64 standard, la paire XX encode 12 bits dont seuls 8 sont utilisés : les 4 bits de poids faible du second char sont des bits de padding. Ici ils ne sont pas nuls. Le flux obtenu est du Base32 (IJAU====, KNC3====, …). On ré-applique la même astuce : chaque ligne Base32 (4 chars + 4 =) a ses

```python
alpha64 = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
nibbles = []
for frag in comment.split():        # chaque "XX=="
    c1, c2 = frag[0], frag[1]
    nibbles.append(alpha64.index(c2) & 0xf)
# regroupement 2-par-2 → octets → texte Base32
```

### analysis: Étape 1 : `K1/IV1` dans les bits de padding (command 2)

Analyse initiale de beth.png : PNG valide 760 × 460, ~13,8 Mio. Un chunk privé aaaa de ~13,7 Mio précède IHDR. Chunk tEXt Comment de ~13 ko plein de fragments XX==. Chaque fragment XX== encode un octet. En base64 standard, la paire XX encode 12 bits dont seuls 8 sont utilisés : les 4 bits de poids faible du second char sont des bits de padding. Ici ils ne sont pas nuls. Le flux obtenu est du Base32 (IJAU====, KNC3====, …). On ré-applique la même astuce : chaque ligne Base32 (4 chars + 4 =) a ses

Documented artifact:
K1=;IV1=

### analysis: Étape 2 : déchiffrement global

Le fichier beth.png fait exactement un multiple de 16 (13 775 536 octets) → cryptogramme *brut* en CBC sans bourrage : step2.bin est un PNG valide de 700 × 360 en apparence. Mais le flux IDAT décompressé fait 470 lignes de 2101 octets au lieu de 360 → 110 lignes cachées sous la zone visible. On reconstruit un PNG avec IHDR patché à 700 × 470 : Les 110 lignes cachées affichent en clair :

```bash
openssl enc -aes-128-cbc -d -nopad \
    -K "$K1" -iv "$IV1" \
    -in beth.png -out step2.bin
```

### analysis: Étape 2 : déchiffrement global (command 2)

Le fichier beth.png fait exactement un multiple de 16 (13 775 536 octets) → cryptogramme *brut* en CBC sans bourrage : step2.bin est un PNG valide de 700 × 360 en apparence. Mais le flux IDAT décompressé fait 470 lignes de 2101 octets au lieu de 360 → 110 lignes cachées sous la zone visible. On reconstruit un PNG avec IHDR patché à 700 × 470 : Les 110 lignes cachées affichent en clair :

```python
import struct, zlib
d = open("step2.bin","rb").read()
# patch IHDR height
hdr = d[8:8+4+4+13+4]
w, h = struct.unpack(">II", hdr[8:16])
new_hdr = hdr[:12] + struct.pack(">II", w, 470) + hdr[20:25]
new_crc = zlib.crc32(new_hdr[4:21]).to_bytes(4, "big")
patched = d[:8] + new_hdr[:-4] + new_crc + d[8+len(hdr):]
open("step2_fixed.png","wb").write(patched)
```

### analysis: Étape 2 : déchiffrement global (command 3)

Le fichier beth.png fait exactement un multiple de 16 (13 775 536 octets) → cryptogramme *brut* en CBC sans bourrage : step2.bin est un PNG valide de 700 × 360 en apparence. Mais le flux IDAT décompressé fait 470 lignes de 2101 octets au lieu de 360 → 110 lignes cachées sous la zone visible. On reconstruit un PNG avec IHDR patché à 700 × 470 : Les 110 lignes cachées affichent en clair :

Documented artifact:
STEP3 / AES-128-CBC
K  = 
IV =

### analysis: Étape 3 : PDF

PDF 1.4 de 19 pages. La page de garde est un tableau d'intitulés (titre, opération, équipe, date, classification) dont la ligne Référence dossier = flag.

```bash
openssl enc -aes-128-cbc -d -nopad \
    -K "$K3" -iv "$IV3" \
    -in step2.bin -out step3.pdf
```

### flag_recovery: Flag

La référence est celle du tableau de la page de garde : par convention non recopiée ici (unique à l'instance).

Documented artifact:
HLB2026{}

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `kiss-of-death/06-papyrus.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/kiss-of-death/06-papyrus.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
