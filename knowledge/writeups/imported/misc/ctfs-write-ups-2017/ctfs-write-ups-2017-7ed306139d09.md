# Ph0wn CTF: Help X-Men Stage 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C557C6E4583DBA96`
> Repository: ctfs/write-ups-2017
> Original path: ph0wn-ctf-2017/misc/helpxmen-stage1-50/README.md
> Source: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/misc/helpxmen-stage1-50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ph 0 Wn CTF 2017
**Difficulty:** 

## Description

Alert! Somebody stole Scotty's (aka Cyclops) glasses! You know, Scotty's glasses help him control the beam of energy that come out of his eyes. Those glasses have been replaced by Recon Jet smart glasses. They look cool, but they have something strange. And they're not the right ones for Scotty. Can you please help Scotty?

## Concept

Alert! Somebody stole Scotty's (aka Cyclops) glasses! You know, Scotty's glasses help him control the beam of energy that come out of his eyes. Those glasses have been replaced by Recon Jet smart glasses. They look cool, but they have something strange. And they're not the right ones for Scotty. Can you please help Scotty?

## Objective

Reproduce the documented solution for Ph0wn CTF: Help X-Men Stage 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution 1: Screenshot on the glasses
- Solution 2: Retrieving the application
- Solution 2: Retrieving the application (command 2)
- Solution 2: Retrieving the application (command 3)

## Phases

### exploitation: Solution 1: Screenshot on the glasses

When the QR code is displayed, connect to the glasses via adb Connect to the glasses:

```bash
adb devices
List of devices attached
291052171	device

adb shell screencap -p /sdcard/stage1.png
adb pull /sdcard/stage1.png .
```

### exploitation: Solution 2: Retrieving the application

Retrieve the application: Unzip the application and find the PNG in the assets:

```bash
adb shell
pm list packages -f
...
package:/data/app/ph0wn.reconjet-1.apk=ph0wn.reconjet
```

### exploitation: Solution 2: Retrieving the application (command 2)

Retrieve the application: Unzip the application and find the PNG in the assets:

```bash
adb pull /data/app/ph0wn.reconjet-1.apk .
469 KB/s (47185 bytes in 0.098s)
```

### exploitation: Solution 2: Retrieving the application (command 3)

Retrieve the application: Unzip the application and find the PNG in the assets:

```bash
unzip ph0wn.reconjet-1.apk -d ph0wn
Archive:  ph0wn.reconjet-1.apk
  inflating: ph0wn/AndroidManifest.xml
 extracting: ph0wn/assets/qrcode.png
...
```

## Source

- Repository: `ctfs/write-ups-2017`
- Path: `ph0wn-ctf-2017/misc/helpxmen-stage1-50/README.md`
- Commit: `29056b28ac3afdc026f36f00a597652149ef3225`
- URL: https://github.com/ctfs/write-ups-2017/blob/29056b28ac3afdc026f36f00a597652149ef3225/ph0wn-ctf-2017/misc/helpxmen-stage1-50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
