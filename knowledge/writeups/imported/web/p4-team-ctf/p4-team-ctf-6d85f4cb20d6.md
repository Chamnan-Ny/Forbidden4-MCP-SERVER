# web200

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CDAB721F286A9542`
> Repository: p4-team/ctf
> Original path: 2015-11-20-dctffinals/web200/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-20-dctffinals/web200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** 2015 11 20 Dctffinals
**Difficulty:** 

## Description

ENG W zadaniu dostajemy link do webowego uploadera plików, oraz informacje, że mamy wyciągnąć jakieś informacje z tabeli flag. Analiza uploadera oraz jego działania pozwala zauważyć, że uploader po załadowaniu pliku pobiera z niego dane exif a następnie na podstawie pola exif.primary.Software wyszukuje w bazie danych oraz wyświetla zdjęcia utworzone tym samym oprogramowaniem. Zastosowaliśmy więc technikę SQL Injection poprzez pole exif, za pomocą skryptu: Który dopisywał nasze zapytanie do pliku i przygotowywał je do wykonania. Zapytanie trafiało do klauzuli where zaraz za porównaniem ze stringiem. Niestety mieliśmy twarde ograniczenie wynoszące 50 znaków dla tego pola exif, co mocno ogranic

## Concept

ENG W zadaniu dostajemy link do webowego uploadera plików, oraz informacje, że mamy wyciągnąć jakieś informacje z tabeli flag. Analiza uploadera oraz jego działania pozwala zauważyć, że uploader po załadowaniu pliku pobiera z niego dane exif a następnie na podstawie pola exif.primary.Software wyszukuje w bazie danych oraz wyświetla zdjęcia utworzone tym samym oprogramowaniem. Zastosowaliśmy więc technikę SQL Injection poprzez pole exif, za pomocą skryptu: Który dopisywał nasze zapytanie do pliku i przygotowywał je do wykonania. Zapytanie trafiało do klauzuli where zaraz za porównaniem ze stringiem. Niestety mieliśmy twarde ograniczenie wynoszące 50 znaków dla tego pola exif, co mocno ogranic

## Objective

Reproduce the documented solution for web200 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- PL (command 2)
- PL (command 3)
- ENG version

## Tools

curl, python, file

## Phases

### analysis: PL

ENG W zadaniu dostajemy link do webowego uploadera plików, oraz informacje, że mamy wyciągnąć jakieś informacje z tabeli flag. Analiza uploadera oraz jego działania pozwala zauważyć, że uploader po załadowaniu pliku pobiera z niego dane exif a następnie na podstawie pola exif.primary.Software wyszukuje w bazie danych oraz wyświetla zdjęcia utworzone tym samym oprogramowaniem. Zastosowaliśmy więc technikę SQL Injection poprzez pole exif, za pomocą skryptu: Który dopisywał nasze zapytanie do pliku

```python
img = pexif.JpegFile.fromFile("file.jpg")
    img.exif.primary.Software = '"&&' + sql + '#'
    img.writeFile('file.jpg')
```

### analysis: PL (command 2)

ENG W zadaniu dostajemy link do webowego uploadera plików, oraz informacje, że mamy wyciągnąć jakieś informacje z tabeli flag. Analiza uploadera oraz jego działania pozwala zauważyć, że uploader po załadowaniu pliku pobiera z niego dane exif a następnie na podstawie pola exif.primary.Software wyszukuje w bazie danych oraz wyświetla zdjęcia utworzone tym samym oprogramowaniem. Zastosowaliśmy więc technikę SQL Injection poprzez pole exif, za pomocą skryptu: Który dopisywał nasze zapytanie do pliku

Documented artifact:
benchmark(~-((select*from flag)like'%" + window + "%'),1)

### analysis: PL (command 3)

ENG W zadaniu dostajemy link do webowego uploadera plików, oraz informacje, że mamy wyciągnąć jakieś informacje z tabeli flag. Analiza uploadera oraz jego działania pozwala zauważyć, że uploader po załadowaniu pliku pobiera z niego dane exif a następnie na podstawie pola exif.primary.Software wyszukuje w bazie danych oraz wyświetla zdjęcia utworzone tym samym oprogramowaniem. Zastosowaliśmy więc technikę SQL Injection poprzez pole exif, za pomocą skryptu: Który dopisywał nasze zapytanie do pliku

Documented artifact:
rlike(if(mid((select*from flag),"+CHARACTER_INDEX+",1)='"+CHARACTER+"','',1))

### analysis: ENG version

In the task we get a link to a web file upoloader and an information that we need to extract some data from flag table. Analysis of the uploader and its behaviour reveals that the uploader, after loading the file, collected exif data and then based on exif.primary.Software finds and displays other pictures made with the same software. We used SQL Injection via exif field using script: This script was adding the query to the file and preparing it for execution. The query was then placed in where

```python
img = pexif.JpegFile.fromFile("file.jpg")
    img.exif.primary.Software = '"&&' + sql + '#'
    img.writeFile('file.jpg')
```

**Expected:** reveals that the uploader, after loading the file, collected exif data and then based on exif.

### analysis: ENG version (command 2)

In the task we get a link to a web file upoloader and an information that we need to extract some data from flag table. Analysis of the uploader and its behaviour reveals that the uploader, after loading the file, collected exif data and then based on exif.primary.Software finds and displays other pictures made with the same software. We used SQL Injection via exif field using script: This script was adding the query to the file and preparing it for execution. The query was then placed in where

Documented artifact:
benchmark(~-((select*from flag)like'%" + window + "%'),1)

**Expected:** reveals that the uploader, after loading the file, collected exif data and then based on exif.

### analysis: ENG version (command 3)

In the task we get a link to a web file upoloader and an information that we need to extract some data from flag table. Analysis of the uploader and its behaviour reveals that the uploader, after loading the file, collected exif data and then based on exif.primary.Software finds and displays other pictures made with the same software. We used SQL Injection via exif field using script: This script was adding the query to the file and preparing it for execution. The query was then placed in where

Documented artifact:
rlike(if(mid((select*from flag),"+CHARACTER_INDEX+",1)='"+CHARACTER+"','',1))

**Expected:** reveals that the uploader, after loading the file, collected exif data and then based on exif.

## Source

- Repository: `p4-team/ctf`
- Path: `2015-11-20-dctffinals/web200/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-20-dctffinals/web200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
