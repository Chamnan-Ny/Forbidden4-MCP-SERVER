# re 300 tryharder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F8BC61109F2B00A`
> Repository: p4-team/ctf
> Original path: 2015-11-20-dctffinals/re_300_tryharder/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-20-dctffinals/re_300_tryharder/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** 2015 11 20 Dctffinals
**Difficulty:** 

## Description

ENG Dostajemy program (elf), do zbadania. W przeciwieństwie do poprzedniego programu tutaj wiemy (czyżby?) od razu co powinniśmy zrobić - podajemy jakiś tekst (flagę) jako parametr w linii poleceń, a program wykonuje kilka sprawdzeń i odpowiada czy flaga jest OK czy nie. Zaczynamy więc analizę testów przeprowadzanych na fladze (od teraz będę używać sformułowań "flaga" i "wprowadzony parametr" zamiennie), jak leci: Test zerowy, sprawdzenie czy flaga nie jest dłuższa niż 0x64 znaki. Oczywiście trywialnie go spełnić (nie podawać dłuższej flagi). Test pierwszy - sprawdzenie czy flaga ma dokładnie 37 znaków długości. Również banalnie go spełnić, starczy podać programowi flagę o odpowiedniej długo

## Concept

ENG Dostajemy program (elf), do zbadania. W przeciwieństwie do poprzedniego programu tutaj wiemy (czyżby?) od razu co powinniśmy zrobić - podajemy jakiś tekst (flagę) jako parametr w linii poleceń, a program wykonuje kilka sprawdzeń i odpowiada czy flaga jest OK czy nie. Zaczynamy więc analizę testów przeprowadzanych na fladze (od teraz będę używać sformułowań "flaga" i "wprowadzony parametr" zamiennie), jak leci: Test zerowy, sprawdzenie czy flaga nie jest dłuższa niż 0x64 znaki. Oczywiście trywialnie go spełnić (nie podawać dłuższej flagi). Test pierwszy - sprawdzenie czy flaga ma dokładnie 37 znaków długości. Również banalnie go spełnić, starczy podać programowi flagę o odpowiedniej długo

## Objective

Reproduce the documented solution for re 300 tryharder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- PL (command 2)
- PL (command 3)
- ENG version

## Tools

python

## Phases

### analysis: PL

ENG Dostajemy program (elf), do zbadania. W przeciwieństwie do poprzedniego programu tutaj wiemy (czyżby?) od razu co powinniśmy zrobić - podajemy jakiś tekst (flagę) jako parametr w linii poleceń, a program wykonuje kilka sprawdzeń i odpowiada czy flaga jest OK czy nie. Zaczynamy więc analizę testów przeprowadzanych na fladze (od teraz będę używać sformułowań "flaga" i "wprowadzony parametr" zamiennie), jak leci: Test zerowy, sprawdzenie czy flaga nie jest dłuższa niż 0x64 znaki. Oczywiście try

Documented artifact:
if ( argc != 2 || strlen(argv[1]) > 0x64 ) {
    tryharder(); // wypisanie błędu i zakończenie działania
}

### analysis: PL (command 2)

ENG Dostajemy program (elf), do zbadania. W przeciwieństwie do poprzedniego programu tutaj wiemy (czyżby?) od razu co powinniśmy zrobić - podajemy jakiś tekst (flagę) jako parametr w linii poleceń, a program wykonuje kilka sprawdzeń i odpowiada czy flaga jest OK czy nie. Zaczynamy więc analizę testów przeprowadzanych na fladze (od teraz będę używać sformułowań "flaga" i "wprowadzony parametr" zamiennie), jak leci: Test zerowy, sprawdzenie czy flaga nie jest dłuższa niż 0x64 znaki. Oczywiście try

Documented artifact:
bool check_1(char *flag) {
  int i;
  for (i = 0; flag[i]; ++i);
  return i == 37;
}

### analysis: PL (command 3)

ENG Dostajemy program (elf), do zbadania. W przeciwieństwie do poprzedniego programu tutaj wiemy (czyżby?) od razu co powinniśmy zrobić - podajemy jakiś tekst (flagę) jako parametr w linii poleceń, a program wykonuje kilka sprawdzeń i odpowiada czy flaga jest OK czy nie. Zaczynamy więc analizę testów przeprowadzanych na fladze (od teraz będę używać sformułowań "flaga" i "wprowadzony parametr" zamiennie), jak leci: Test zerowy, sprawdzenie czy flaga nie jest dłuższa niż 0x64 znaki. Oczywiście try

Documented artifact:
int check(char *s) {
  signed int i;
  uint32_t v2_0 = 0;
  uint64_t v2_1 = 0;

  v2_0 = strlen(s);
  for ( i = 5; i > 64) >> 25) 
        - (v2_1 >> 63));
  return result == 25830287;
}

### analysis: ENG version

We get a binary (elf), do work with. Unlike in previous task, this time we know (do we really?) what to do from the beginning - we input some text (we assume a flag) as a parameter in command line and the program checks it and tells us if the flag is good or not. We start the analysis of the tests that are performed on the flag (from now on I will use flag and input parameter to name the same thing), as follows: Test zero, we check if the flag is not longer than 0x64 characters. Trivial to do (j

Documented artifact:
if ( argc != 2 || strlen(argv[1]) > 0x64 ) {
    tryharder(); // print error and exit
}

### analysis: ENG version (command 2)

We get a binary (elf), do work with. Unlike in previous task, this time we know (do we really?) what to do from the beginning - we input some text (we assume a flag) as a parameter in command line and the program checks it and tells us if the flag is good or not. We start the analysis of the tests that are performed on the flag (from now on I will use flag and input parameter to name the same thing), as follows: Test zero, we check if the flag is not longer than 0x64 characters. Trivial to do (j

Documented artifact:
bool check_1(char *flag) {
  int i;
  for (i = 0; flag[i]; ++i);
  return i == 37;
}

### analysis: ENG version (command 3)

We get a binary (elf), do work with. Unlike in previous task, this time we know (do we really?) what to do from the beginning - we input some text (we assume a flag) as a parameter in command line and the program checks it and tells us if the flag is good or not. We start the analysis of the tests that are performed on the flag (from now on I will use flag and input parameter to name the same thing), as follows: Test zero, we check if the flag is not longer than 0x64 characters. Trivial to do (j

Documented artifact:
int check(char *s) {
  signed int i;
  uint32_t v2_0 = 0;
  uint64_t v2_1 = 0;

  v2_0 = strlen(s);
  for ( i = 5; i > 64) >> 25) 
        - (v2_1 >> 63));
  return result == 25830287;
}

## Source

- Repository: `p4-team/ctf`
- Path: `2015-11-20-dctffinals/re_300_tryharder/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-11-20-dctffinals/re_300_tryharder/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
