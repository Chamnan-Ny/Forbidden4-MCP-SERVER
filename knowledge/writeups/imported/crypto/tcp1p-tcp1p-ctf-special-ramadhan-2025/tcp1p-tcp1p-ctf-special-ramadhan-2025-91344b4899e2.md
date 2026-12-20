# PoC Solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24AECA5AFC5E132C`
> Repository: TCP1P/TCP1P-CTF-Special-Ramadhan-2025
> Original path: Crypto/Cube Cute/solver/PoC-Solver.md
> Source: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Crypto/Cube%20Cute/solver/PoC-Solver.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** TCP 1 P CTF Special Ramadhan 2025
**Difficulty:** 

## Description

Pada tantangan Cryptography kali ini, peserta diberikan sebuah output ciphertext yang telah dienkripsi dengan metode RSA modulus n = p³ (kubus bilangan prima).

## Concept

Title : Cube Cute 2 Type : Easy->Hard - Cryptography By @WanZKey

## Objective

Reproduce the documented solution for PoC Solver and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution :

## Tools

python, file, pycryptodome

## Phases

### exploitation: Solution :

1. Cari Akar Kubik (n) = p = integer_cube_root(n) -> p = ?... 2. Hitung (Phi) φ(n) = phi = p² * (p - 1). 3. Hitung Private Key (d) = d = inverse(e, phi). 4. Dekripsi Ciphertext = m = pow(c, d, n). 5. Konversi ke Teks = flag = long_to_bytes(m).decode(). Berikut Script Solver untuk menyelesaikan tantangan ini: Script Solver: @WanZKey from Crypto.Util.number import long_to_bytes, inverse Output.txt n = 6308986577467650991222675283997252081891452470636824809240521688756046526099069809745820553834038

**Expected:** Output.

### exploitation: Solution :

1. Cari Akar Kubik (n) = p = integer_cube_root(n) -> p = ?... 2. Hitung (Phi) φ(n) = phi = p² * (p - 1). 3. Hitung Private Key (d) = d = inverse(e, phi). 4. Dekripsi Ciphertext = m = pow(c, d, n). 5. Konversi ke Teks = flag = long_to_bytes(m).decode(). Berikut Script Solver untuk menyelesaikan tantangan ini: Script Solver: @WanZKey from Crypto.Util.number import long_to_bytes c = 759211273067433922963992034647885450662599416410705236429702408831148036835632595433847526546086813688570833808701975

**Expected:** return mid elif cube < n: low = mid + 1 else: high = mid - 1 return high m = integer_cube_root(c) flag = long_to_bytes(m) print(flag.

## Source

- Repository: `TCP1P/TCP1P-CTF-Special-Ramadhan-2025`
- Path: `Crypto/Cube Cute/solver/PoC-Solver.md`
- Commit: `3f9c899e896c517ff981599e894aee0ce3a11d75`
- URL: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Crypto/Cube%20Cute/solver/PoC-Solver.md
- Source: https://github.com/TCP1P/TCP1P-CTF-Special-Ramadhan-2025/blob/3f9c899e896c517ff981599e894aee0ce3a11d75/Crypto/Cube%20Cute%202/solver/PoC-Solver.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
