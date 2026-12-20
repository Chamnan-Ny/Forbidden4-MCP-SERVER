# OpenToAll CTF 2015: Android Oh No!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-320D9FC95D26C1A8`
> Repository: ctfs/write-ups-2015
> Original path: opentoall-ctf-2015/misc/android-oh-no/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/misc/android-oh-no/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Opentoall CTF 2015
**Difficulty:** 

## Description

by Eriner and Brehret N This challenge revolves around finding an encrypted apk, and then decrypting it to get the flag. The first place many people likely checked was in the app folder, located at mnt/android-4.4-r2/data/app. The app found here is titled: net.opentoall.flag.flag-1.apk. This app is a red herring, and upon opening the app, it shows a picture of a red fish and says "I'm here to distract you". This app was to be ignored, and had no useful information. It wasn't the encrypted app the challenge described. In the user storage directory, mnt/android-4.4-r2/data/media/0 the file encrypted.nothingtoseehere.apk can be found. A shortcut, in this case, would be to use find to remove the

## Concept

by Eriner and Brehret N This challenge revolves around finding an encrypted apk, and then decrypting it to get the flag. The first place many people likely checked was in the app folder, located at mnt/android-4.4-r2/data/app. The app found here is titled: net.opentoall.flag.flag-1.apk. This app is a red herring, and upon opening the app, it shows a picture of a red fish and says "I'm here to distract you". This app was to be ignored, and had no useful information. It wasn't the encrypted app the challenge described. In the user storage directory, mnt/android-4.4-r2/data/media/0 the file encrypted.nothingtoseehere.apk can be found. A shortcut, in this case, would be to use find to remove the

## Objective

Reproduce the documented solution for OpenToAll CTF 2015: Android Oh No! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, openssl, radare2

## Phases

### analysis: Write-up

by Eriner and Brehret N This challenge revolves around finding an encrypted apk, and then decrypting it to get the flag. The first place many people likely checked was in the app folder, located at mnt/android-4.4-r2/data/app. The app found here is titled: net.opentoall.flag.flag-1.apk. This app is a red herring, and upon opening the app, it shows a picture of a red fish and says "I'm here to distract you". This app was to be ignored, and had no useful information. It wasn't the encrypted app th

**Expected:** shell@android ~/mnt/android-4.4-r2/data/media/0 # file encrypted.nothingtoseehere.apk
encrypted.nothingtoseehere.apk: data

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `opentoall-ctf-2015/misc/android-oh-no/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/opentoall-ctf-2015/misc/android-oh-no/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
