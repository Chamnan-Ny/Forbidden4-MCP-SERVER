# 9447 CTF 2015: gife cp now

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C28A4C257406F4B7`
> Repository: ctfs/write-ups-2015
> Original path: 9447-ctf-2015/steganography/gife-up-now/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/9447-ctf-2015/steganography/gife-up-now/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on two writeups. One by PPP and one by sophia.re. We are given a gif that displays several QR codes in succession: The first thing we can do is split the gif into its individual frames using ImageMagick's convert: Afterwards we can decode the QR codes in a simple manner with this python script that uses a python library named zbarlight: There are several images that can't be decoded. Some are just plain white frames, such as target-10.png and others just overlay parts of previous frames (Please correct if I am wrong) and are missing some rows, such as target-85.png: We fix the broken QR codes by hand and move the non-white QR codes to another directory for anot

## Concept

by polym This writeup is based on two writeups. One by PPP and one by sophia.re. We are given a gif that displays several QR codes in succession: The first thing we can do is split the gif into its individual frames using ImageMagick's convert: Afterwards we can decode the QR codes in a simple manner with this python script that uses a python library named zbarlight: There are several images that can't be decoded. Some are just plain white frames, such as target-10.png and others just overlay parts of previous frames (Please correct if I am wrong) and are missing some rows, such as target-85.png: We fix the broken QR codes by hand and move the non-white QR codes to another directory for anot

## Objective

Reproduce the documented solution for 9447 CTF 2015: gife cp now and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python

## Phases

### analysis: Write-up

by polym This writeup is based on two writeups. One by PPP and one by sophia.re. We are given a gif that displays several QR codes in succession: The first thing we can do is split the gif into its individual frames using ImageMagick's convert: Afterwards we can decode the QR codes in a simple manner with this python script that uses a python library named zbarlight: There are several images that can't be decoded. Some are just plain white frames, such as target-10.png and others just overlay pa

```bash
+bash-4.3$ for i in {0..88}; do [[ -f targets/target-"$i".png ]] && python2.7 qrdecode.py targets/target-"$i".png; done
targets/target-0.png ['two']
targets/target-1.png ['parts']
targets/target-5.png ['all']
targets/target-8.png ['lower']
targets/target-12.png ['add']
targets/target-16.png ['9447{']
targets/target-20.png ['to']
targets/target-21.png ['start']
targets/target-25.png ['and']
targets/target-28.png ['{']
targets/target-32.png ['to']
targets/target-35.png ['the']
targets/target-39.png ['end']
targets/target-43.png ['first']
targets/target-47.png ['looks']
targets/target-48.png ['like']
targets/target-52.png ["'7do'"]
targets/target-55.png ['cut']
targets/target-59.png ['off']
targets/target-63.png ['450ms']
targets/target-67.png ['second']
targets/target-68.png ['like']
targets/target-72.png ['https://www.youtube.com/watch?v=5xxTkB5bGy4']
targets/target-77.png ['like']
targets/target-81.png ['faucet']
targets/target-85.png ['script']
```

**Expected:** +bash-4.3$ convert gife-489b98cd6221896fa3d10c6dc51e2fb5.gif pics/target.png
+bash-4.3$ tree pics
pics
├── target-0.png
├── target-1.png
├── target-10.png
├── target-11.png
├── target-12.png
[...]
├── target-87.png
├── target-88.png
└── target-9.png

0 directories, 89 files
...
+bash-4.3$ for i in {0..88}; do python2.7 qrdecode.py pics/target-$i.png; done
pics/target-0.png ['two']
pics/target-1.png ['parts']
pics/target-2.png None
pics/target-3.png None
pics/target-4.png None
pics/target-5.png None
pics/target-6.png None
pics/target-7.png None
pics/target-8.png ['lower']
pics/target-9.png None
pics/target-10.png None
[...]
ics/target-80.png None
pics/target-81.png ['faucet']
pics/target-82.png None
pics/target-83.png None
pics/target-84.png None
pics/target-85.png None
pics/target-86.png None
pics/target-87.png None
pics/target-88.png None
...
+bash-4.3$ mkdir targets
+bash-4.3$ md5 -r pics/* | grep -v 'a8bbd848b849292f9e584276fe4db8ad' | awk '{print $2}' | while read f; do cp "$f" targets/; done

### analysis: Write-up (command 2)

by polym This writeup is based on two writeups. One by PPP and one by sophia.re. We are given a gif that displays several QR codes in succession: The first thing we can do is split the gif into its individual frames using ImageMagick's convert: Afterwards we can decode the QR codes in a simple manner with this python script that uses a python library named zbarlight: There are several images that can't be decoded. Some are just plain white frames, such as target-10.png and others just overlay pa

```bash
+bash-4.3$  identify -format "%T\n" gife-489b98cd6221896fa3d10c6dc51e2fb5.gif | tr -d '0\n' | tr '4' '.' | tr '5' '-' && echo
-..-----...-..--------...-..-----...-..-----...-..--------...-..--------...-..--------...
```

**Expected:** +bash-4.3$ convert gife-489b98cd6221896fa3d10c6dc51e2fb5.gif pics/target.png
+bash-4.3$ tree pics
pics
├── target-0.png
├── target-1.png
├── target-10.png
├── target-11.png
├── target-12.png
[...]
├── target-87.png
├── target-88.png
└── target-9.png

0 directories, 89 files
...
+bash-4.3$ for i in {0..88}; do python2.7 qrdecode.py pics/target-$i.png; done
pics/target-0.png ['two']
pics/target-1.png ['parts']
pics/target-2.png None
pics/target-3.png None
pics/target-4.png None
pics/target-5.png None
pics/target-6.png None
pics/target-7.png None
pics/target-8.png ['lower']
pics/target-9.png None
pics/target-10.png None
[...]
ics/target-80.png None
pics/target-81.png ['faucet']
pics/target-82.png None
pics/target-83.png None
pics/target-84.png None
pics/target-85.png None
pics/target-86.png None
pics/target-87.png None
pics/target-88.png None
...
+bash-4.3$ mkdir targets
+bash-4.3$ md5 -r pics/* | grep -v 'a8bbd848b849292f9e584276fe4db8ad' | awk '{print $2}' | while read f; do cp "$f" targets/; done

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `9447-ctf-2015/steganography/gife-up-now/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/9447-ctf-2015/steganography/gife-up-now/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
