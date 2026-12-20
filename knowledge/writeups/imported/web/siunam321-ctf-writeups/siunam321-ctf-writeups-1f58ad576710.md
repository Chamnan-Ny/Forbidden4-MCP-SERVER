# Remote code execution via polyglot web shell upload

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-74930331606FC1B9`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Remote code execution via polyglot web shell upload! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: Remote code execution via polyglot web shell upload! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Remote code execution via polyglot web shell upload and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation
- Exploitation (command 2)

## Tools

file, exiftool

## Phases

### exploitation: Exploitation

Home page: Login as user wiener: In previous labs, we found the image upload function is vulnerable. Let's try to upload a PHP web shell: However, it rejects because our uploaded file is not a valid image. To bypass this, we can upload a polyglot file. Polyglot is a valid form of multiple different file types. Now, we can use exiftool to add "comment", which is the PHP web shell code! Note: The jpg image must be a valid image file. Then, you can use exiftool to verify it: After that, we can uplo

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6]
└─# exiftool info exploit.php                                                    
[...]
Comment                         : 
[...]

### exploitation: Exploitation (command 2)

Home page: Login as user wiener: In previous labs, we found the image upload function is vulnerable. Let's try to upload a PHP web shell: However, it rejects because our uploaded file is not a valid image. To bypass this, we can upload a polyglot file. Polyglot is a valid form of multiple different file types. Now, we can use exiftool to add "comment", which is the PHP web shell code! Note: The jpg image must be a valid image file. Then, you can use exiftool to verify it: After that, we can uplo

Documented artifact:
┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6]
└─# exiftool -Comment='' exploit.jpg -o exploit.php

**Expected:** ┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6]
└─# exiftool info exploit.php                                                    
[...]
Comment                         : 
[...]

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/File-Upload-Vulnerabilities/FUV-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
