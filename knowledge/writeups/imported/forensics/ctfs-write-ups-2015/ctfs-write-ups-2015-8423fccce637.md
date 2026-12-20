# EasyCTF 2015: Corrupted (375)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05DAAA5984E0FB7F`
> Repository: ctfs/write-ups-2015
> Original path: easyctf-2015/forensics/corrupted/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/corrupted/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Easyctf 2015
**Difficulty:** 

## Description

by polym This write-up is based on following write-ups: We are given an image of Yuno Gasai: It seems to be broken, but the hints tell us that it is not broken, but hiding stuff - most likely it changed bits in the original image. So we try to find the original image that this modified one is based on. This can be done by following these steps: Search for "Yuno Gasai" on Set the search options to only display pictures the same resolution as the modified version (130x130) Download the first non-broken image that represents the modified version Upload the non-broken image on to find similar images Select all resolutions to see only similar versions of this non-broken image Again, set the resol

## Concept

by polym This write-up is based on following write-ups: We are given an image of Yuno Gasai: It seems to be broken, but the hints tell us that it is not broken, but hiding stuff - most likely it changed bits in the original image. So we try to find the original image that this modified one is based on. This can be done by following these steps: Search for "Yuno Gasai" on Set the search options to only display pictures the same resolution as the modified version (130x130) Download the first non-broken image that represents the modified version Upload the non-broken image on to find similar images Select all resolutions to see only similar versions of this non-broken image Again, set the resol

## Objective

Reproduce the documented solution for EasyCTF 2015: Corrupted (375) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python

## Phases

### analysis: Write-up

by polym This write-up is based on following write-ups: We are given an image of Yuno Gasai: It seems to be broken, but the hints tell us that it is not broken, but hiding stuff - most likely it changed bits in the original image. So we try to find the original image that this modified one is based on. This can be done by following these steps: Search for "Yuno Gasai" on Set the search options to only display pictures the same resolution as the modified version (130x130) Download the first non-b

```bash
ls -l yuno.jpg
-rw-r--r--@ 1 xxx  xxx  6851 Jan  1 17:15 yuno.jpg
cd yunos/
ls -lS
total 264
-rw-r--r--@ 1 xxx  xxx  11211 Jan  4 09:05 10376136_803663996379870_881095011285469366_n.jpg
-rw-r--r--  1 xxx  xxx   6944 Jan  4 09:05 srS9LECHDAQ.jpg
-rw-r--r--  1 xxx  xxx   6943 Jan  4 09:05 72IAXH3Uf5M.jpg
-rw-r--r--  1 xxx  xxx   6932 Jan  4 09:07 tiUPEUczHYY.jpg
-rw-r--r--  1 xxx  xxx   6932 Jan  4 09:06 w_A8FR5avZc.jpg
-rw-r--r--  1 xxx  xxx   6931 Jan  4 09:07 0OcpdtbgLqY.jpg
-rw-r--r--  1 xxx  xxx   6897 Jan  4 09:06 nj8xr2wl0TM.jpg
-rw-r--r--  1 xxx  xxx   6893 Jan  4 09:06 jPpfSGtlCxY.jpg
-rw-r--r--  1 xxx  xxx   6892 Jan  4 09:05 VrRG4olxM9Y.jpg
-rw-r--r--  1 xxx  xxx   6878 Jan  4 09:06 QJlbvqtQgMQ.jpg
-rw-r--r--  1 xxx  xxx   6855 Jan  4 09:06 _A7qy52f8Vw.jpg
-rw-r--r--  1 xxx  xxx   6853 Jan  4 09:05 LYHxH-8DBsE.jpg
-rw-r--r--  1 xxx  xxx   6853 Jan  4 09:06 qkimpnfZfqM.jpg
-rw-r--r--  1 xxx  xxx   6851 Jan  4 09:06 5WzbbhtpMkQ.jpg
-rw-r--r--  1 xxx  xxx   6845 Jan  4 09:05 -nw21lTOJDA.jpg
-rw-r--r--  1 xxx  xxx   6234 Jan  4 09:06 10931434_890605537650928_5977686544027780096_n.jpg
```

### analysis: Write-up (command 2)

by polym This write-up is based on following write-ups: We are given an image of Yuno Gasai: It seems to be broken, but the hints tell us that it is not broken, but hiding stuff - most likely it changed bits in the original image. So we try to find the original image that this modified one is based on. This can be done by following these steps: Search for "Yuno Gasai" on Set the search options to only display pictures the same resolution as the modified version (130x130) Download the first non-b

```bash
diff .
.
0001180: 9f96 810b 0ad8 e175 263a b334 990a bbc9  .......u&:.4....
0001190: 1e17 0c4f 903c c31e 39f4 d35c 8ecc df13  ...O.<..9..\....
00011a0: 16c7 4c9c e346 39b7 cb72 5e8a 7319 321c  ..L..F9..r^.s.2.
00011b0: dc77 ad0b d8f4 9199 5164 f861 0e5d 989c  .w......Qd.a.]..
00011c0: 33b9 3927 f7eb 6770 8f17 5b29 969e 1a8a  3.9'..gp..[)....
00011d0: eac8 9d80 1cb0 4cac 83ee 5e9a f9a1 66e3  ......L...^...f.
00011e0: 4abb 3aa8 8208 5dd4 e43b 0df5 60d8 7b7e  J.:...]..;..`.{~
00011f0: e20b 7cd1 fe46 9a45 18f8 7e20 7e79 d624  ..|..F.E..~ ~y.$
```

### analysis: Write-up (command 3)

by polym This write-up is based on following write-ups: We are given an image of Yuno Gasai: It seems to be broken, but the hints tell us that it is not broken, but hiding stuff - most likely it changed bits in the original image. So we try to find the original image that this modified one is based on. This can be done by following these steps: Search for "Yuno Gasai" on Set the search options to only display pictures the same resolution as the modified version (130x130) Download the first non-b

```bash
python2.7 bytediff.py yuno.jpg 5WzbbhtpMkQ.jpg
0000[...]0000
0110010101100001011100110111100101100011011101000110011001111011011110010111010101101110011011110110111100110000011011110110111101101111011011110110111101101111011011110110111101101111011011110110111101101111001100000110111101111101
0000[...]0000
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `easyctf-2015/forensics/corrupted/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/easyctf-2015/forensics/corrupted/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
