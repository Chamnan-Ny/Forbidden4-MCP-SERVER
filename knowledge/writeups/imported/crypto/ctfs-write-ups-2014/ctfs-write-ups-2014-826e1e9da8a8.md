# tinyCTF 2014: ECB, it’s easy as 123

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B1FD4BF4320013D`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/ecb-its-easy-as-123/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/ecb-its-easy-as-123/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Let’s extract the provided cry300.zip file: The extracted cry300 file is another ZIP archive: So let’s unzip it as well: The extracted task.txt file says: Somebody leaked a still from the upcoming Happy Feet Three movie, which will be released in 4K, but Warner Bros. was smart enough to encrypt it. But those idiots used a black and white bmp format, and that wasn't their biggest mistake. Show 'em who's boss and get the flag. The BMP file is not actually a valid image file because it is encrypted. Its first few bytes are interesting: The Salted prefix indicates this file is encrypted using OpenSSL. The next 8 bytes (ab 31 b5 e5 ca 3d b9 4d) are the salt that was used to encrypt the file. The

## Concept

Let’s extract the provided cry300.zip file: The extracted cry300 file is another ZIP archive: So let’s unzip it as well: The extracted task.txt file says: Somebody leaked a still from the upcoming Happy Feet Three movie, which will be released in 4K, but Warner Bros. was smart enough to encrypt it. But those idiots used a black and white bmp format, and that wasn't their biggest mistake. Show 'em who's boss and get the flag. The BMP file is not actually a valid image file because it is encrypted. Its first few bytes are interesting: The Salted prefix indicates this file is encrypted using OpenSSL. The next 8 bytes (ab 31 b5 e5 ca 3d b9 4d) are the salt that was used to encrypt the file. The

## Objective

Reproduce the documented solution for tinyCTF 2014: ECB, it’s easy as 123 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file, openssl

## Phases

### analysis: Write-up

Let’s extract the provided cry300.zip file: The extracted cry300 file is another ZIP archive: So let’s unzip it as well: The extracted task.txt file says: Somebody leaked a still from the upcoming Happy Feet Three movie, which will be released in 4K, but Warner Bros. was smart enough to encrypt it. But those idiots used a black and white bmp format, and that wasn't their biggest mistake. Show 'em who's boss and get the flag. The BMP file is not actually a valid image file because it is encrypted

```bash
unzip cry300.zip
Archive:  cry300.zip
  inflating: cry300
```

**Expected:** Show 'em who's boss and get the flag.

### analysis: Write-up (command 2)

Let’s extract the provided cry300.zip file: The extracted cry300 file is another ZIP archive: So let’s unzip it as well: The extracted task.txt file says: Somebody leaked a still from the upcoming Happy Feet Three movie, which will be released in 4K, but Warner Bros. was smart enough to encrypt it. But those idiots used a black and white bmp format, and that wasn't their biggest mistake. Show 'em who's boss and get the flag. The BMP file is not actually a valid image file because it is encrypted

```bash
file cry300
cry300: Zip archive data, at least v2.0 to extract
```

**Expected:** Show 'em who's boss and get the flag.

### analysis: Write-up (command 3)

Let’s extract the provided cry300.zip file: The extracted cry300 file is another ZIP archive: So let’s unzip it as well: The extracted task.txt file says: Somebody leaked a still from the upcoming Happy Feet Three movie, which will be released in 4K, but Warner Bros. was smart enough to encrypt it. But those idiots used a black and white bmp format, and that wasn't their biggest mistake. Show 'em who's boss and get the flag. The BMP file is not actually a valid image file because it is encrypted

```bash
unzip cry300
Archive:  cry300
  inflating: ecb.bmp
  inflating: task.txt
```

**Expected:** Show 'em who's boss and get the flag.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/ecb-its-easy-as-123/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/ecb-its-easy-as-123/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
