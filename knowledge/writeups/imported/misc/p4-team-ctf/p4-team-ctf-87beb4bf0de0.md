# hd44780 embedded 150

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1279BD65C71428BC`
> Repository: p4-team/ctf
> Original path: 2015-12-27-32c3/hd44780_embedded_150/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-27-32c3/hd44780_embedded_150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2015 12 27 32 C 3
**Difficulty:** 

## Description

The logic states of the GPIOs have been recorded Figure out the displayed message. You're gonna need this here

## Concept

The logic states of the GPIOs have been recorded Figure out the displayed message. You're gonna need this here

## Objective

Reproduce the documented solution for hd44780 embedded 150 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- PL (command 2)
- ENG version
- ENG version (command 2)

## Tools

file

## Phases

### analysis: PL

ENG Dostajemy paczkę z sześcioma zdjęciami i sześcioma plikami, które zostały nazwane RSPI_GPIO_23.txt. Na zdjęciach widzimy 4 wierszowy wyświetlacz podłączony do raspberry pi. Po nazwie zadania możemy wywnioskować, że jest to wyświetlacz oparty o sterownik Hitachi HD44780. Pliki tekstowe zawierają dwie linijki danych pierwsza to czas, druga stan lini. Ze zdjęć widać, że wyświetlacz i raspberry podłaczone są w następujący sposób: Haczykiem w tym zadaniu okazuje się to że wyświetlacz jest czterow

Documented artifact:
GPIO07 -> RS
GPIO08 -> CLK
GPIO25 -> BIT4
GPIO24 -> BIT5
GPIO23 -> BIT6
GPIO18 -> BIT7

### analysis: PL (command 2)

ENG Dostajemy paczkę z sześcioma zdjęciami i sześcioma plikami, które zostały nazwane RSPI_GPIO_23.txt. Na zdjęciach widzimy 4 wierszowy wyświetlacz podłączony do raspberry pi. Po nazwie zadania możemy wywnioskować, że jest to wyświetlacz oparty o sterownik Hitachi HD44780. Pliki tekstowe zawierają dwie linijki danych pierwsza to czas, druga stan lini. Ze zdjęć widać, że wyświetlacz i raspberry podłaczone są w następujący sposób: Haczykiem w tym zadaniu okazuje się to że wyświetlacz jest czterow

Documented artifact:
######################
#EOM                 #
#The flag 32C3_Never_#
#_let_you_down_Never_#
#_gonna_give_you_up_ #
######################

### analysis: ENG version

We got the archive with six pictures and six text files named like RSPI_GPIO_23.txt. In the pictures we can see a four rows LCD display interfaced with raspberry pi according to the task name we can assume it is based on Hitachi HD44780 controller. Every text file contains two lines with plenty of floating point values each. According to the pictures we know that the diplay and raspberry are connected as follows: A catch in this task is that the display has four rows, while the controler orginal

Documented artifact:
GPIO07 -> RS
GPIO08 -> CLK
GPIO25 -> BIT4
GPIO24 -> BIT5
GPIO23 -> BIT6
GPIO18 -> BIT7

**Expected:** output of read.

### analysis: ENG version (command 2)

We got the archive with six pictures and six text files named like RSPI_GPIO_23.txt. In the pictures we can see a four rows LCD display interfaced with raspberry pi according to the task name we can assume it is based on Hitachi HD44780 controller. Every text file contains two lines with plenty of floating point values each. According to the pictures we know that the diplay and raspberry are connected as follows: A catch in this task is that the display has four rows, while the controler orginal

Documented artifact:
######################
#EOM                 #
#The flag 32C3_Never_#
#_let_you_down_Never_#
#_gonna_give_you_up_ #
######################

**Expected:** output of read.

## Source

- Repository: `p4-team/ctf`
- Path: `2015-12-27-32c3/hd44780_embedded_150/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-12-27-32c3/hd44780_embedded_150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
