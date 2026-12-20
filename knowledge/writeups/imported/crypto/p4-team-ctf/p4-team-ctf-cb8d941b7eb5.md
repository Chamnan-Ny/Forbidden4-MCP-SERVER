# 4042 crypto 100

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B69B838606A00CA`
> Repository: p4-team/ctf
> Original path: 2015-12-05-seccon/4042_crypto_100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/4042_crypto_100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2015 12 05 Seccon
**Difficulty:** 

## Description

4042 (Misc/Crypto, 100p) PL ENG Dostajemy plik który mamy zdekodować. Podpowiedź stanowi 4042 oraz rok 2005. Pozwala nam to dotrzeć do RFC4042: https://www.ietf.org/rfc/rfc4042.txt które w ramach żartu opisuje kodowanie UTF-9. Domyślamy się, że właśnie z takim kodowaniem mamy do czynienia i w celu odczytania flagi musimy napisać dekoder. Każdy znak jest kodowany na 9 bitach, gdzie najstarszy bit oznacza że znak jest kontynuowany na kolejnym bajcie. Pozostałe bity określają znak. Piszemy więc prosty kod: Który dla ciągu bitów oraz pozycji startowej zwraca zdekodowany znak oraz ostanią użytą pozycję. Dane wejściowe traktujemy jako liczbę w systemie ósemkowym a następnie dekodujemy za pomocą przygotowanego skryptu. W efekcie dostajemy flagę: czyli: <REDACTED_FLAG>

## Concept

4042 (Misc/Crypto, 100p) PL ENG Dostajemy plik który mamy zdekodować. Podpowiedź stanowi 4042 oraz rok 2005. Pozwala nam to dotrzeć do RFC4042: https://www.ietf.org/rfc/rfc4042.txt które w ramach żartu opisuje kodowanie UTF-9. Domyślamy się, że właśnie z takim kodowaniem mamy do czynienia i w celu odczytania flagi musimy napisać dekoder. Każdy znak jest kodowany na 9 bitach, gdzie najstarszy bit oznacza że znak jest kontynuowany na kolejnym bajcie. Pozostałe bity określają znak. Piszemy więc prosty kod: Który dla ciągu bitów oraz pozycji startowej zwraca zdekodowany znak oraz ostanią użytą pozycję. Dane wejściowe traktujemy jako liczbę w systemie ósemkowym a następnie dekodujemy za pomocą przygotowanego skryptu. W efekcie dostajemy flagę: czyli: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for 4042 crypto 100 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG version

## Tools

python, file

## Phases

### analysis: ENG version

We get a file which we are supposed to decode. A starting point is 4042 and year 2005. This leads us to RFC4042: https://www.ietf.org/rfc/rfc4042.txt which is a joke describing UTF-9 encoding. We assume we will have to decode input file using this strange encoding so we need a decoder. Each character is encoded on 9 bits, where the most significant bit signals that the character is continued on another byte. Rest of the bits are left for the data itself. We make a simple decoder: We treat input

```python
def convert_single_char(start_pos, bits):
    end_pos = 9
    continuation = int(bits[start_pos])
    character = bits[start_pos + 1:start_pos + 9]
    c = int(character, 2)
    if continuation:
        character = bits[start_pos + 9:start_pos + 18]
        c <<= 8
        c += int(character, 2)
        end_pos += 9
    return unichr(c), end_pos
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-12-05-seccon/4042_crypto_100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-05-seccon/4042_crypto_100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
