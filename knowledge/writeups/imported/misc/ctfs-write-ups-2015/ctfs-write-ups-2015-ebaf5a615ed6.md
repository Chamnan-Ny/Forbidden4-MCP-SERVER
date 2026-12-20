# Securinets Quals CTF 2015: Google

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3D2FFED4854DC3B`
> Repository: ctfs/write-ups-2015
> Original path: securinets-ctf-2015/stegano/google/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/securinets-ctf-2015/stegano/google/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Securinets CTF 2015
**Difficulty:** 

## Description

by polym This write-up is loosely based on a writeup by ipushino. We are given a PNG that display the Google Home Page: At closer look, we notice some magenta (made out of mixing blue and red values) dots. We use the pixels.py tool in combination with grep to find magenta pixels: The blue values look like they could be represented in ASCII, so let's do exactly that: This is not the correct flag, but by reordering the alpha-numerical characters we can get python2015, which is the flag!

## Concept

by polym This write-up is loosely based on a writeup by ipushino. We are given a PNG that display the Google Home Page: At closer look, we notice some magenta (made out of mixing blue and red values) dots. We use the pixels.py tool in combination with grep to find magenta pixels: The blue values look like they could be represented in ASCII, so let's do exactly that: This is not the correct flag, but by reordering the alpha-numerical characters we can get python2015, which is the flag!

## Objective

Reproduce the documented solution for Securinets Quals CTF 2015: Google and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Phases

### analysis: Write-up

by polym This write-up is loosely based on a writeup by ipushino. We are given a PNG that display the Google Home Page: At closer look, we notice some magenta (made out of mixing blue and red values) dots. We use the pixels.py tool in combination with grep to find magenta pixels: The blue values look like they could be represented in ASCII, so let's do exactly that: This is not the correct flag, but by reordering the alpha-numerical characters we can get python2015, which is the flag!

```bash
+bash4.3$ python2.7 ./pixels.py google.png | grep -E '[0-9]+ 0 [0-9]+ [0-9]+'
255 0 112 255
255 0 121 255
255 0 110 255
255 0 53 255
255 0 116 255
255 0 50 255
255 0 49 255
255 0 104 255
255 0 111 255
255 0 48 255
```

### analysis: Write-up (command 2)

by polym This write-up is loosely based on a writeup by ipushino. We are given a PNG that display the Google Home Page: At closer look, we notice some magenta (made out of mixing blue and red values) dots. We use the pixels.py tool in combination with grep to find magenta pixels: The blue values look like they could be represented in ASCII, so let's do exactly that: This is not the correct flag, but by reordering the alpha-numerical characters we can get python2015, which is the flag!

Documented artifact:
+bash4.3$ python2.7 ./pixels,py grep -E '255 0 [0-9]+' | awk '{print $3}' | while read d; do printf $(printf '\%o' "$d"); done && echo
pyn5t21ho0

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `securinets-ctf-2015/stegano/google/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/securinets-ctf-2015/stegano/google/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
