# misc 100 doesnt matter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8830B58B0051416`
> Repository: p4-team/ctf
> Original path: 2015-10-02-dctf/misc_100_doesnt_matter/readme.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-02-dctf/misc_100_doesnt_matter/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 2015 10 02 Dctf
**Difficulty:** 

## Description

ENG W zadaniu dostajemy obrazek png z zepsutym nagłówkiem. Rozpakowujemy zawartość pliku i za pomocą pozyskanych pikseli tworzymy obrazek, w którym ukryta jest flaga. Musimy ustawić dobre wymiary obrazka, które różnią sie od odczytanych z nagłówka. Po paru próbach odnajdujemy właściwe wartości.

## Concept

ENG W zadaniu dostajemy obrazek png z zepsutym nagłówkiem. Rozpakowujemy zawartość pliku i za pomocą pozyskanych pikseli tworzymy obrazek, w którym ukryta jest flaga. Musimy ustawić dobre wymiary obrazka, które różnią sie od odczytanych z nagłówka. Po paru próbach odnajdujemy właściwe wartości.

## Objective

Reproduce the documented solution for misc 100 doesnt matter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL Version
- ENG Version

## Tools

python, file

## Phases

### analysis: PL Version

ENG W zadaniu dostajemy obrazek png z zepsutym nagłówkiem. Rozpakowujemy zawartość pliku i za pomocą pozyskanych pikseli tworzymy obrazek, w którym ukryta jest flaga. Musimy ustawić dobre wymiary obrazka, które różnią sie od odczytanych z nagłówka. Po paru próbach odnajdujemy właściwe wartości.

```python
from PIL import Image
with open('zlibdec.bin','rb') as f:
	data=f.read()
im = Image.frombytes('RGB',(891,550),data)
im.show()
```

### analysis: ENG Version

We get png picture with broken header checksum. With pixels extracted from file we make picture using them. We have to set good size of picture and mode, since data from broken header are misleading. After some trials we can easly find right values.

```python
from PIL import Image
with open('zlibdec.bin','rb') as f:
	data=f.read()
im = Image.frombytes('RGB',(891,550),data)
im.show()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-02-dctf/misc_100_doesnt_matter/readme.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-02-dctf/misc_100_doesnt_matter/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
