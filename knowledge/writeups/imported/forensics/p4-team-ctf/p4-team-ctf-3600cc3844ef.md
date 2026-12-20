# for 400 blocks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BBCCC2FF051F0202`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/for_400_blocks/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/for_400_blocks/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

I recovered as much data as I could. Can you recover the flag? Download data3 ENG PL Let's look at hexdump of the file. It contains some SQL-like text: missing. Patching the file allows us to work with the database. Let's look at contents: chunk is in 11 parts. Concatenating them in the most obvious order doesn't work, so we had to bruteforce it - after all it's only 11! or 39,916,800 combinations. Using getblobs.sh, doit.py and to_image.py in this order, we were able to get image, containing flag. PL version Obejrzyjmy hexdump pliku. Zawiera tekst podobny do SQLa: Po spatchowaniu danych, możemy pracować. Spójrzmy na zawartość: częściach. Połączenie ich w oczywisty sposób nie działa, więc ko

## Concept

I recovered as much data as I could. Can you recover the flag? Download data3 ENG PL Let's look at hexdump of the file. It contains some SQL-like text: missing. Patching the file allows us to work with the database. Let's look at contents: chunk is in 11 parts. Concatenating them in the most obvious order doesn't work, so we had to bruteforce it - after all it's only 11! or 39,916,800 combinations. Using getblobs.sh, doit.py and to_image.py in this order, we were able to get image, containing flag. PL version Obejrzyjmy hexdump pliku. Zawiera tekst podobny do SQLa: Po spatchowaniu danych, możemy pracować. Spójrzmy na zawartość: częściach. Połączenie ich w oczywisty sposób nie działa, więc ko

## Objective

Reproduce the documented solution for for 400 blocks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Blocks (Forensics, 400p)
- Blocks (Forensics, 400p) (command 2)
- Blocks (Forensics, 400p) (command 3)

## Tools

file

## Phases

### analysis: Blocks (Forensics, 400p)

I recovered as much data as I could. Can you recover the flag? Download data3 ENG PL Let's look at hexdump of the file. It contains some SQL-like text: missing. Patching the file allows us to work with the database. Let's look at contents: chunk is in 11 parts. Concatenating them in the most obvious order doesn't work, so we had to bruteforce it - after all it's only 11! or 39,916,800 combinations. Using getblobs.sh, doit.py and to_image.py in this order, we were able to get image, containing fl

Documented artifact:
00000220  00 00 00 81 14 04 07 17  15 15 01 82 0b 74 61 62  |.............tab|
00000230  6c 65 64 61 74 61 64 61  74 61 05 43 52 45 41 54  |ledatadata.CREAT|
00000240  45 20 54 41 42 4c 45 20  22 64 61 74 61 22 20 28  |E TABLE "data" (|
00000250  0a 09 60 49 44 60 09 49  4e 54 45 47 45 52 20 4e  |..`ID`.INTEGER N|
00000260  4f 54 20 4e 55 4c 4c 20  50 52 49 4d 41 52 59 20  |OT NULL PRIMARY |

### analysis: Blocks (Forensics, 400p) (command 2)

I recovered as much data as I could. Can you recover the flag? Download data3 ENG PL Let's look at hexdump of the file. It contains some SQL-like text: missing. Patching the file allows us to work with the database. Let's look at contents: chunk is in 11 parts. Concatenating them in the most obvious order doesn't work, so we had to bruteforce it - after all it's only 11! or 39,916,800 combinations. Using getblobs.sh, doit.py and to_image.py in this order, we were able to get image, containing fl

Documented artifact:
SQLite version {target_ip} 2015-07-29 20:00:57
Enter ".help" for usage hints.
Connected to a transient in-memory database.
Use ".open FILENAME" to reopen on a persistent database.
sqlite> .open dat
sqlite> .tables
category  data    
sqlite> .schema category
CREATE TABLE `category` (
	`ID`	INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
	`Cat`	TEXT NOT NULL
);
sqlite> SELECT * FROM category;
1|CHRM
2|IDAT
3|ICCP
4|IHDR
5|TEXT
6|TIME
7|PLTE
8|TRNS
sqlite> .schema data
CREATE TABLE "data" (
	`ID`	INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
	`Data`	BLOB NOT NULL,
	`Cat`	INTEGER NOT NULL
);
sqlite> SELECT ID, Cat FROM data;
1|2
2|2
3|2
4|2
5|2
6|7
7|4
8|2
9|2
10|2
11|2
12|8
13|2
14|2

### analysis: Blocks (Forensics, 400p) (command 3)

I recovered as much data as I could. Can you recover the flag? Download data3 ENG PL Let's look at hexdump of the file. It contains some SQL-like text: missing. Patching the file allows us to work with the database. Let's look at contents: chunk is in 11 parts. Concatenating them in the most obvious order doesn't work, so we had to bruteforce it - after all it's only 11! or 39,916,800 combinations. Using getblobs.sh, doit.py and to_image.py in this order, we were able to get image, containing fl

Documented artifact:
00000220  00 00 00 81 14 04 07 17  15 15 01 82 0b 74 61 62  |.............tab|
00000230  6c 65 64 61 74 61 64 61  74 61 05 43 52 45 41 54  |ledatadata.CREAT|
00000240  45 20 54 41 42 4c 45 20  22 64 61 74 61 22 20 28  |E TABLE "data" (|
00000250  0a 09 60 49 44 60 09 49  4e 54 45 47 45 52 20 4e  |..`ID`.INTEGER N|
00000260  4f 54 20 4e 55 4c 4c 20  50 52 49 4d 41 52 59 20  |OT NULL PRIMARY |

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/for_400_blocks/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/for_400_blocks/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
