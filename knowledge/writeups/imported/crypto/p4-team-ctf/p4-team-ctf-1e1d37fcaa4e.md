# 4 messages (crypto 100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35AC73B3218B9D19`
> Repository: p4-team/ctf
> Original path: 2017-08-25-hackit/crypto100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/crypto100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2017 08 25 Hackit
**Difficulty:** 

## Description

PL In the task we get 4 Playfair ciphertexts and we know that the plaintext starts with Good evening hackit two thousand seventeen. We actually approached this in a bit unconventional way, since the first attack we found was a heuristic to recover message from a single ciphertext with no plaintext known at all described here: http://practicalcryptography.com/cryptanalysis/stochastic-searching/cryptanalysis-playfair/ So we simply proceed with this and recover plaintexts within seconds: And the matrix keys: Now with some luck, guessing and 5x5 matrix column/row shifts we figure out the codewords: So the flag is: <REDACTED_FLAG>

## Concept

PL In the task we get 4 Playfair ciphertexts and we know that the plaintext starts with Good evening hackit two thousand seventeen. We actually approached this in a bit unconventional way, since the first attack we found was a heuristic to recover message from a single ciphertext with no plaintext known at all described here: http://practicalcryptography.com/cryptanalysis/stochastic-searching/cryptanalysis-playfair/ So we simply proceed with this and recover plaintexts within seconds: And the matrix keys: Now with some luck, guessing and 5x5 matrix column/row shifts we figure out the codewords: So the flag is: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for 4 messages (crypto 100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ENG
- ENG (command 2)
- PL version
- PL version (command 2)

## Phases

### analysis: ENG

PL In the task we get 4 Playfair ciphertexts and we know that the plaintext starts with Good evening hackit two thousand seventeen. We actually approached this in a bit unconventional way, since the first attack we found was a heuristic to recover message from a single ciphertext with no plaintext known at all described here: http://practicalcryptography.com/cryptanalysis/stochastic-searching/cryptanalysis-playfair/ So we simply proceed with this and recover plaintexts within seconds: And the ma

Documented artifact:
TBDEFGLMNOPQRSUVWXYZHACKI
WXZTUVERISBCDYAHKLFGOPQMN
NGEDACFHRBLMOIKSTUPQXYZVW
UVWXZCRYPTOABDEFGHIKLMNQS

**Expected:** GOOD EVENING HACKIT TWO THOUSAND SEVENTEEN IN THIS TINY BROCURE WE WOULD LIKE TO DESCRIBE HOW IT IS TO BE A PLAYFAIR CRYPTOR NO DOUBT IT IS EASY AS HECK BUT YOU GOT TO HAVE A PIECE OF PAPER ALL THE TIME WE BET THERE IS NO CONVINIENCE NOW LETS CUT THE SHIT RESTORE THE MATRIX KEYS FOR EACH CIPHERTEXT THEN TAKE FIRST SIX LETTERS THEN COMBINE THEM TO GET HER AND YOU WILL GET THE FLAG

### analysis: ENG (command 2)

PL In the task we get 4 Playfair ciphertexts and we know that the plaintext starts with Good evening hackit two thousand seventeen. We actually approached this in a bit unconventional way, since the first attack we found was a heuristic to recover message from a single ciphertext with no plaintext known at all described here: http://practicalcryptography.com/cryptanalysis/stochastic-searching/cryptanalysis-playfair/ So we simply proceed with this and recover plaintexts within seconds: And the ma

Documented artifact:
hackit
isvery
danger
crypto

**Expected:** GOOD EVENING HACKIT TWO THOUSAND SEVENTEEN IN THIS TINY BROCURE WE WOULD LIKE TO DESCRIBE HOW IT IS TO BE A PLAYFAIR CRYPTOR NO DOUBT IT IS EASY AS HECK BUT YOU GOT TO HAVE A PIECE OF PAPER ALL THE TIME WE BET THERE IS NO CONVINIENCE NOW LETS CUT THE SHIT RESTORE THE MATRIX KEYS FOR EACH CIPHERTEXT THEN TAKE FIRST SIX LETTERS THEN COMBINE THEM TO GET HER AND YOU WILL GET THE FLAG

### analysis: PL version

W zadaniu dostajemy 4 szyfrogramy Playfair i wiemy że plaintext zaczyna się od Good evening hackit two thousand seventeen. Podeszliśmy do tego zadania trochę niekonwencjonalnie, bo pierwszy atak na który trafiliśmy to była heurystyka do odzyskiwania wiadomości na podstawie jednego szyfrogramu bez żadnej znajomości plaintextu opisana tutaj: http://practicalcryptography.com/cryptanalysis/stochastic-searching/cryptanalysis-playfair/ Uruchomiliśmy więc solver i w kilka sekund odzyskaliśmy wiadomości

Documented artifact:
TBDEFGLMNOPQRSUVWXYZHACKI
WXZTUVERISBCDYAHKLFGOPQMN
NGEDACFHRBLMOIKSTUPQXYZVW
UVWXZCRYPTOABDEFGHIKLMNQS

**Expected:** GOOD EVENING HACKIT TWO THOUSAND SEVENTEEN IN THIS TINY BROCURE WE WOULD LIKE TO DESCRIBE HOW IT IS TO BE A PLAYFAIR CRYPTOR NO DOUBT IT IS EASY AS HECK BUT YOU GOT TO HAVE A PIECE OF PAPER ALL THE TIME WE BET THERE IS NO CONVINIENCE NOW LETS CUT THE SHIT RESTORE THE MATRIX KEYS FOR EACH CIPHERTEXT THEN TAKE FIRST SIX LETTERS THEN COMBINE THEM TO GET HER AND YOU WILL GET THE FLAG

### analysis: PL version (command 2)

W zadaniu dostajemy 4 szyfrogramy Playfair i wiemy że plaintext zaczyna się od Good evening hackit two thousand seventeen. Podeszliśmy do tego zadania trochę niekonwencjonalnie, bo pierwszy atak na który trafiliśmy to była heurystyka do odzyskiwania wiadomości na podstawie jednego szyfrogramu bez żadnej znajomości plaintextu opisana tutaj: http://practicalcryptography.com/cryptanalysis/stochastic-searching/cryptanalysis-playfair/ Uruchomiliśmy więc solver i w kilka sekund odzyskaliśmy wiadomości

Documented artifact:
hackit
isvery
danger
crypto

**Expected:** GOOD EVENING HACKIT TWO THOUSAND SEVENTEEN IN THIS TINY BROCURE WE WOULD LIKE TO DESCRIBE HOW IT IS TO BE A PLAYFAIR CRYPTOR NO DOUBT IT IS EASY AS HECK BUT YOU GOT TO HAVE A PIECE OF PAPER ALL THE TIME WE BET THERE IS NO CONVINIENCE NOW LETS CUT THE SHIT RESTORE THE MATRIX KEYS FOR EACH CIPHERTEXT THEN TAKE FIRST SIX LETTERS THEN COMBINE THEM TO GET HER AND YOU WILL GET THE FLAG

## Source

- Repository: `p4-team/ctf`
- Path: `2017-08-25-hackit/crypto100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-08-25-hackit/crypto100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
