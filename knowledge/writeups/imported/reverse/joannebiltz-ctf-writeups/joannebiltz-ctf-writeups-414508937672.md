# Zerion (malware, 1315 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-31CD6FC684BE1F81`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/malware_zerion/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/malware_zerion/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You are given a PHP file. Looking at the code you see it is encoding in ROT13 and base64 then reversing the text. I reversed the long string and used Cyberchef to decode ROT13 and base64. The result is PHP code. Inside the code you find the flag.

## Concept

You are given a PHP file. Looking at the code you see it is encoding in ROT13 and base64 then reversing the text. I reversed the long string and used Cyberchef to decode ROT13 and base64. The result is PHP code. Inside the code you find the flag.

## Objective

Reproduce the documented solution for Zerion (malware, 1315 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, cyberchef

## Phases

### exploitation: Solution

You are given a PHP file. Looking at the code you see it is encoding in ROT13 and base64 then reversing the text. I reversed the long string and used Cyberchef to decode ROT13 and base64. The result is PHP code. Inside the code you find the flag.

Documented artifact:
$L66Rgr=explode(base64_decode("Pz4="),file_get_contents(__FILE__));
$L6CRgr=array(base64_decode("L3gvaQ=="),base64_decode("eA=="),base64_decode(strrev(str_rot13($L66Rgr[1]))));
$L7CRgr = "d6d666e70e43a3aeaec1be01341d9f9d";
preg_replace($L6CRgr[0],serialize(eval($L6CRgr[2])),$L6CRgr[1]);exit();

**Expected:** The result is PHP code.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/malware_zerion/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/malware_zerion/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
