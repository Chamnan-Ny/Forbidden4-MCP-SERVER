# Th3Jackers CTF 2015: Easy stegano

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70CAC995239C3889`
> Repository: ctfs/write-ups-2015
> Original path: th3jackers-ctf-2015/stegano/steg100/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/stegano/steg100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** Th 3 Jackers CTF 2015
**Difficulty:** 

## Description

by polym This write-up is based on a write-up by ctf-team. Using the file command, we see that we are given a JPG. Neither binwalk nor foremost detect any additional files hidden in the JPG, so we open the JPG with a hexeditor. We search for the footer signature of the JPG, which is always FFD9 in hexadecimal and find additional data after the JPG officially ends: This data says K="KhtgduHjj"Guess?, which is a hint to the outguess steganography program. K="KhtgduHjj" means that the password (or Key) is KhtgduHjj. Applying outguess on the JPG yields something interesting: The base64 encoding is a red herring and we just have to apply rot13 to it to get the flag: The flag is Wouha_Uyou_F0UunD_

## Concept

by polym This write-up is based on a write-up by ctf-team. Using the file command, we see that we are given a JPG. Neither binwalk nor foremost detect any additional files hidden in the JPG, so we open the JPG with a hexeditor. We search for the footer signature of the JPG, which is always FFD9 in hexadecimal and find additional data after the JPG officially ends: This data says K="KhtgduHjj"Guess?, which is a hint to the outguess steganography program. K="KhtgduHjj" means that the password (or Key) is KhtgduHjj. Applying outguess on the JPG yields something interesting: The base64 encoding is a red herring and we just have to apply rot13 to it to get the flag: The flag is Wouha_Uyou_F0UunD_

## Objective

Reproduce the documented solution for Th3Jackers CTF 2015: Easy stegano and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python, file, binwalk, foremost

## Phases

### analysis: Write-up

by polym This write-up is based on a write-up by ctf-team. Using the file command, we see that we are given a JPG. Neither binwalk nor foremost detect any additional files hidden in the JPG, so we open the JPG with a hexeditor. We search for the footer signature of the JPG, which is always FFD9 in hexadecimal and find additional data after the JPG officially ends: This data says K="KhtgduHjj"Guess?, which is a hint to the outguess steganography program. K="KhtgduHjj" means that the password (or

```bash
+bash-4.3$ outguess -k KhtgduHjj -r d30b7599498d0e8cf28f2cd9a7c9b9ba out.txt
Unknown data type of d30b7599498d0e8cf28f2cd9a7c9b9ba
+bash-4.3$ mv d30b7599498d0e8cf28f2cd9a7c9b9ba{,.jpg}
+bash-4.3$ outguess -k KhtgduHjj -r d30b7599498d0e8cf28f2cd9a7c9b9ba.jpg out.txt
Reading d30b7599498d0e8cf28f2cd9a7c9b9ba.jpg....
Extracting usable bits:   40455 bits
Steg retrieve: seed: 146, len: 33
+bash-4.3$ cat out.txt
Jbhun_Hlbh_S0HhaQ_GU3_SyNnt0K_==
+bash-4.3$ cat out.txt  | base64 --decode | phd
00000000  25 b8 6e 9f  f1 e5 6e 1f  d2 d0 78 5a  43 f1 94 df  │%·n·│··n·│··xZ│C···│
00000010  f4 b2 36 7b  74 2b                                  │··6{│t+│
00000016
```

**Expected:** we see that we are given a JPG.

### analysis: Write-up (command 2)

by polym This write-up is based on a write-up by ctf-team. Using the file command, we see that we are given a JPG. Neither binwalk nor foremost detect any additional files hidden in the JPG, so we open the JPG with a hexeditor. We search for the footer signature of the JPG, which is always FFD9 in hexadecimal and find additional data after the JPG officially ends: This data says K="KhtgduHjj"Guess?, which is a hint to the outguess steganography program. K="KhtgduHjj" means that the password (or

```bash
+bash-4.3$ python -c 'print "Jbhun_Hlbh_S0HhaQ_GU3_SyNnt0K_==".encode("rot13")'
Wouha_Uyou_F0UunD_TH3_FlAag0X_==
```

**Expected:** we see that we are given a JPG.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `th3jackers-ctf-2015/stegano/steg100/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/th3jackers-ctf-2015/stegano/steg100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
