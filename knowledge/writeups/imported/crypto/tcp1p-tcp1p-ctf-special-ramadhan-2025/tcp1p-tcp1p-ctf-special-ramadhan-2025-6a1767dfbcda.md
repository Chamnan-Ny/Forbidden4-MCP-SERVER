# Tabel Konsep Algoritma Enkripsi XOR-CBC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E19BD6F5791516E7`
> Repository: TCP1P/TCP1P-CTF-Special-Ramadhan-2025
> Original path: Crypto/Motor CB-XR/solver/PoC-Solver.md
> Source: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Crypto/Motor%20CB-XR/solver/PoC-Solver.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** TCP 1 P CTF Special Ramadhan 2025
**Difficulty:** 

## Description

Pada tantangan Kriptografi ini, peserta diharapkan bisa memahami mengenai alogritma enkripsi XOR-CBC menggunakan skema 12 Block dengan 96 Bytes, tujuan tantangan ini adalah beserta dapat memulihkan "output.txt" file tersebut di dekripsi kembali agar dapat mengetahui isi file tersebut, karena flagnya berada di file "output.txt" tersebut.

## Concept

Title : Motor CB-XR Type : Easy->Medium - Cryptography By @WanZKey

## Objective

Reproduce the documented solution for Tabel Konsep Algoritma Enkripsi XOR-CBC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution :

## Tools

python, file

## Phases

### exploitation: Solution :

1. Parse the ciphertext/Menguraikan CipherText Pertama, kita perlu mengurai ciphertext yang diberikan dan memisahkan IV dari sisa data. 2. Recover the key/Memulihkan Kunci Kedua, karna sudah mengetahui format awal flag yakni "RAMADAN{", kita dapat mencari/memulihkan kuncinya. 3. Decrypt the ciphertext/ Melakukan Dekripsi Pada Ciphertext ketiga, sekarang jika sudah mendapatkan "Key", kita dapat mendekripsi seluruh ciphertext tersebut menjadi plaintext/teks normal kembali. Berikut implementasi Scr

**Expected:** output.

## Source

- Repository: `TCP1P/TCP1P-CTF-Special-Ramadhan-2025`
- Path: `Crypto/Motor CB-XR/solver/PoC-Solver.md`
- Commit: `3f9c899e896c517ff981599e894aee0ce3a11d75`
- URL: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Crypto/Motor%20CB-XR/solver/PoC-Solver.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
