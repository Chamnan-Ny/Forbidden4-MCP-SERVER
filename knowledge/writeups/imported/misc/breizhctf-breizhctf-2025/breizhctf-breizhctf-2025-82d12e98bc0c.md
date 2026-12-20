# ishihara

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B469BA60C0014E8E`
> Repository: BreizhCTF/breizhctf-2025
> Original path: misc/ishihara/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/misc/ishihara/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

BreizhCTF 2025 - Ishihara ==========================

## Concept

BreizhCTF 2025 - Ishihara ==========================

## Objective

Reproduce the documented solution for ishihara and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Méthode 2 - Custom colors remapping
- Méthode 2 - Custom colors remapping (command 2)

## Tools

python

## Phases

### analysis: Méthode 2 - Custom colors remapping

La méthode la plus adaptée pour résoudre le challenge consiste à identifier les couleurs composant les lettres, et celles composant le fond de planche. Pour cela, deux solutions. La première repose sur l'utilisation de l'outil pipette (disponible sur paint, navigateur, ...) pour récupérer les différents code couleurs. La deuxième solution consiste à parser les images pixel par pixel, et ajouter chaque nouvelle couleur à une liste. Les couleurs découvertes en premiers correspondent à celles utili

```python
#!/usr/bin/env python3

from PIL import Image
import zipfile

def main():
    archive = zipfile.ZipFile('../dist/Ishihara.zip', 'r')
    flag_size = len(archive.namelist())  # Nombre de lettres

    new_colors = []
    zip_img = archive.open(f"0.png")  # On récupère la première image
    img = Image.open(zip_img)
    img_data = img.getdata()  # On lit ses pixels
    for color in img_data:
        if color not in new_colors:
            new_colors.append(color)
            print(color)  # On affiche les couleurs dans l'ordre de découverte

if __name__ == "__main__":
    main()
```

**Expected:** (255, 255, 255)
(190, 185, 103)
(232, 14, 38)
(216, 159, 104)
(77, 188, 119)
(252, 138, 39)
(159, 169, 44)
(29, 163, 48)
(167, 127, 65)
(219, 113, 29)
(154, 50, 15)
(228, 177, 150)
(233, 127, 103)
(104, 188, 64)
(118, 98, 87)
(159, 170, 154)
(149, 195, 131)

### analysis: Méthode 2 - Custom colors remapping (command 2)

La méthode la plus adaptée pour résoudre le challenge consiste à identifier les couleurs composant les lettres, et celles composant le fond de planche. Pour cela, deux solutions. La première repose sur l'utilisation de l'outil pipette (disponible sur paint, navigateur, ...) pour récupérer les différents code couleurs. La deuxième solution consiste à parser les images pixel par pixel, et ajouter chaque nouvelle couleur à une liste. Les couleurs découvertes en premiers correspondent à celles utili

```python
#!/usr/bin/env python3

from PIL import Image
import zipfile

# On identifie toutes les couleurs qui sont "autour" des lettres.
BAD_COLORS = [
    (255, 255, 255),
    (190, 185, 103),
    (232, 14, 38),
    (216, 159, 104),
    (77, 188, 119),
    (252, 138, 39),
    (159, 169, 44),
    (29, 163, 48),
    (167, 127, 65),
    (219, 113, 29),
    (154, 50, 15)
]

def main():
    archive = zipfile.ZipFile('../dist/Ishihara.zip', 'r')
    flag_size = len(archive.namelist())  # Nombre de lettres
    flag_image = Image.new('1', (800 * flag_size, 800))  # Image vierge de la taile du flag

    for i in range(flag_size):  # Pour chaque image de l'archive
        zip_img = archive.open(f"{i}.png")
        img = Image.open(zip_img)
        img_data = img.getdata()  # On lit ses pixels
        filtered_image = Image.new('1', img.size)
        filtered_data = []  # On créer son équivalent "filtré"
        for color in img_data:  # On parcour chaque pixels et on ajoute un pixel
            if color not in BAD_COLORS: # noir ou blanc en fonction des couleurs
                filtered_data.append(0)
            else:
                filtered_data.append(1)
        filtered_image.putdata(filtered_data)
        flag_image.paste(filtered_image, (800*i, 0))  # On ajoute la lettre au flag

    flag_image.save("flag.png")
    flag_image.show()

if __name__ == "__main__":
    main()
```

**Expected:** (255, 255, 255)
(190, 185, 103)
(232, 14, 38)
(216, 159, 104)
(77, 188, 119)
(252, 138, 39)
(159, 169, 44)
(29, 163, 48)
(167, 127, 65)
(219, 113, 29)
(154, 50, 15)
(228, 177, 150)
(233, 127, 103)
(104, 188, 64)
(118, 98, 87)
(159, 170, 154)
(149, 195, 131)

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `misc/ishihara/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/misc/ishihara/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
