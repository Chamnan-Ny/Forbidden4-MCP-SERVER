# stegano 1 100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8A06AA5992BEE83`
> Repository: p4-team/ctf
> Original path: 2015-12-05-seccon/stegano_1_100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/stegano_1_100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 2015 12 05 Seccon
**Difficulty:** 

## Description

Find image files in the file Please input flag like this format-->SECCON{* } PL ENG Dostajemy plik o rozszerzeniu .gpjb. Polecenie file rozpoznaje go jako gif: Ale po otworzeniu tego pliku w hexedytorze okazuje się że plik ten składa się w rzeczywistości z dużej liczby obrazów sklejonych w jeden. Domyślamy się że "gpjb" pochodzi od rozszerzeń .gif, .png, .jpg oraz .bmp. Piszemy na szybko skrypt w pythonie który dzieli te pliki na fragmenty (szukając odpowiednich headerów formatów): Następnie uruchamiamy go i otrzymujemy sporo obrazów, z których każdy odpowiada jednemu znakowi: Po przepisaniu: <REDACTED_FLAG> Z powodu błedu w zadaniu flaga nie przechodziła sprawdzenia, więc do opisu zad

## Concept

Find image files in the file Please input flag like this format-->SECCON{* } PL ENG Dostajemy plik o rozszerzeniu .gpjb. Polecenie file rozpoznaje go jako gif: Ale po otworzeniu tego pliku w hexedytorze okazuje się że plik ten składa się w rzeczywistości z dużej liczby obrazów sklejonych w jeden. Domyślamy się że "gpjb" pochodzi od rozszerzeń .gif, .png, .jpg oraz .bmp. Piszemy na szybko skrypt w pythonie który dzieli te pliki na fragmenty (szukając odpowiednich headerów formatów): Następnie uruchamiamy go i otrzymujemy sporo obrazów, z których każdy odpowiada jednemu znakowi: Po przepisaniu: <REDACTED_FLAG> Z powodu błedu w zadaniu flaga nie przechodziła sprawdzenia, więc do opisu zad

## Objective

Reproduce the documented solution for stegano 1 100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steganography 1 (Stegano, 100p)
- ENG version

## Tools

python, file

## Phases

### analysis: Steganography 1 (Stegano, 100p)

Find image files in the file Please input flag like this format-->SECCON{* } PL ENG Dostajemy plik o rozszerzeniu .gpjb. Polecenie file rozpoznaje go jako gif: Ale po otworzeniu tego pliku w hexedytorze okazuje się że plik ten składa się w rzeczywistości z dużej liczby obrazów sklejonych w jeden. Domyślamy się że "gpjb" pochodzi od rozszerzeń .gif, .png, .jpg oraz .bmp. Piszemy na szybko skrypt w pythonie który dzieli te pliki na fragmenty (szukając odpowiednich headerów formatów): Następnie uru

```python
import re

data = open('MrFusion.gpjb', 'rb').read()

def findndx(str, data):
    return [m.start() for m in re.finditer(str, data)]

ext = {
    '.gif': 'GIF89a',
    '.png': '\x89PNG',
    '.bmp': 'BM',
    '.jpg': '\xFF\xD8\xFF\xE0'
}

for ext, pat in ext.iteritems():
    for n in findndx(pat, data):
        open('out.' + str(n) + ext, 'wb').write(data[n:])
```

### analysis: ENG version

We are given a file with .gpjb extension. File command recognises it as a gif: But after checking the file in hexeditor it turns out that the file is composed of large number of concantenated images. We guess that "gpjb" extension stands for gif, png, jpg and bmp file formats. We have written quick and dirty script to split file into fragments (according to format headers): After execution, script generated a lot of images, each of which represented single flag character: After rewrite: SECCON{O

```python
import re

data = open('MrFusion.gpjb', 'rb').read()

def findndx(str, data):
    return [m.start() for m in re.finditer(str, data)]

ext = {
    '.gif': 'GIF89a',
    '.png': '\x89PNG',
    '.bmp': 'BM',
    '.jpg': '\xFF\xD8\xFF\xE0'
}

for ext, pat in ext.iteritems():
    for n in findndx(pat, data):
        open('out.' + str(n) + ext, 'wb').write(data[n:])
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-12-05-seccon/stegano_1_100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/stegano_1_100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
