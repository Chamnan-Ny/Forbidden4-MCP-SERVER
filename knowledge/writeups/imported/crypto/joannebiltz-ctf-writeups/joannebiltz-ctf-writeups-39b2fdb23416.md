# BlackCat (malware, 211 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A03775401CB884E`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/malware_blackcat/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/malware_blackcat/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

With a little googling I learned about chosen plaintext attacks. In the files we are given there is a folder with the victim's encrypted files. I opened the cat png image and copied the first line of hex, converted to binary and xored it against the first line of hex from the encrypted png. 10001001010100000100111001000111000011010000101000011010000010100000000000000000000000000000110101001001010010000100010001010010 cat png 11101010001111110011110100101010011000100110100001110101011000110110001101101111011100110110000000100110001010100010101100111011 encrypted png Then I xored the results with the hex from the flag file. 0010100000001010000101100001110100000110000011000000100001001001000011

## Concept

With a little googling I learned about chosen plaintext attacks. In the files we are given there is a folder with the victim's encrypted files. I opened the cat png image and copied the first line of hex, converted to binary and xored it against the first line of hex from the encrypted png. 10001001010100000100111001000111000011010000101000011010000010100000000000000000000000000000110101001001010010000100010001010010 cat png 11101010001111110011110100101010011000100110100001110101011000110110001101101111011100110110000000100110001010100010101100111011 encrypted png Then I xored the results with the hex from the flag file. 0010100000001010000101100001110100000110000011000000100001001001000011

## Objective

Reproduce the documented solution for BlackCat (malware, 211 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

With a little googling I learned about chosen plaintext attacks. In the files we are given there is a folder with the victim's encrypted files. I opened the cat png image and copied the first line of hex, converted to binary and xored it against the first line of hex from the encrypted png. 10001001010100000100111001000111000011010000101000011010000010100000000000000000000000000000110101001001010010000100010001010010 cat png 11101010001111110011110100101010011000100110100001110101011000110110001

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/malware_blackcat/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/malware_blackcat/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
