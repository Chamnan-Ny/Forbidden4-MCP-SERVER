# Pragyan CTF 2015: Hackerz

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B8C1503BF9D2D458`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/android/hackerz/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/android/hackerz/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym When decompiling the circle.apk application file with jadx, we see four Java files: In b.java, we see a base64 encoded string, eTB1XzRyM180X2g0Y2szcg==. By base64 decoding this string, we get the flag: The flag is y0u_4r3_4_h4ck3r.

## Concept

by polym When decompiling the circle.apk application file with jadx, we see four Java files: In b.java, we see a base64 encoded string, eTB1XzRyM180X2g0Y2szcg==. By base64 decoding this string, we get the flag: The flag is y0u_4r3_4_h4ck3r.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Hackerz and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

file, jadx

## Phases

### analysis: Write-up

by polym When decompiling the circle.apk application file with jadx, we see four Java files: In b.java, we see a base64 encoded string, eTB1XzRyM180X2g0Y2szcg==. By base64 decoding this string, we get the flag: The flag is y0u_4r3_4_h4ck3r.

```bash
jadx -x circle.apk
INFO  - output directory: circle
INFO  - loading ...
WARN  - Indent < 0
INFO  - processing ...
INFO  - done
tree
.
├── AndroidManifest.xml
└── com
	└── pragyan
		└── circle
			├── Main.java
			├── a.java
			├── b.java
			└── c.java

3 directories, 5 files
```

**Expected:** we see four Java files: In b.

### analysis: Write-up (command 2)

by polym When decompiling the circle.apk application file with jadx, we see four Java files: In b.java, we see a base64 encoded string, eTB1XzRyM180X2g0Y2szcg==. By base64 decoding this string, we get the flag: The flag is y0u_4r3_4_h4ck3r.

```bash
base64 --decode <<< 'eTB1XzRyM180X2g0Y2szcg=='
y0u_4r3_4_h4ck3r
```

**Expected:** we see four Java files: In b.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/android/hackerz/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/android/hackerz/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
