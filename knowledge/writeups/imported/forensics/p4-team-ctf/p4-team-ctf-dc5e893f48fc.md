# for 50 tort

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BEDAE46C94E0A5C7`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/for_50_tort/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/for_50_tort/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

Kick Tort Teen (Forensics, 50p) Anagram, anyone? Download ENG PL We start by converting the xls file to csv. Then we load up the values into a python script that counts the number occurences: It turns out that there are 256 different numbers in the file, let's try swapping each number with its index in the list of all numbers that appear in the file. decode.cpp We get a ELF file that prints out the flag: <REDACTED_FLAG> PL version Pierwsze co zrobimy to przekonwertujemy spredsheeta do csv. Wartości wczytamy do prostego programu w pythonie zwracającego wystąpienia poszczególnych liczb: Okazuje się, że w pliku znajduje się 256 różnych liczb, spróbujmy zatem zastąpić każdą liczbę jej pozycją w liście wszystkich liczb które występują w tekście. decode.cpp Dostajemy plik ELF który po uruchomieniu wypisuje nam flagę: <REDACTED_FLAG>

## Concept

Kick Tort Teen (Forensics, 50p) Anagram, anyone? Download ENG PL We start by converting the xls file to csv. Then we load up the values into a python script that counts the number occurences: It turns out that there are 256 different numbers in the file, let's try swapping each number with its index in the list of all numbers that appear in the file. decode.cpp We get a ELF file that prints out the flag: <REDACTED_FLAG> PL version Pierwsze co zrobimy to przekonwertujemy spredsheeta do csv. Wartości wczytamy do prostego programu w pythonie zwracającego wystąpienia poszczególnych liczb: Okazuje się, że w pliku znajduje się 256 różnych liczb, spróbujmy zatem zastąpić każdą liczbę jej pozycją w liście wszystkich liczb które występują w tekście. decode.cpp Dostajemy plik ELF który po uruchomieniu wypisuje nam flagę: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for for 50 tort and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
occurences = []
for i in range(1000):
	occurences.append(0)

for y in data:
	for x in y:
		occurences[x]=occurences[x]+1

for i in range(len(occurences)):
	print(i, occurences[i])`
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
occurences = []
for i in range(1000):
	occurences.append(0)

for y in data:
	for x in y:
		occurences[x]=occurences[x]+1

for i in range(len(occurences)):
	print(i, occurences[i])`
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/for_50_tort/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/for_50_tort/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
