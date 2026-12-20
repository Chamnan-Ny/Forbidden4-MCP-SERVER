# Pragyan CTF 2015: Put on your reading glasses

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62F1BB3EE0FC3AC8`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/stegano/put_on_your_reading_glasses/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/stegano/put_on_your_reading_glasses/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym Opening the test.html file with a web-browser of your choice, we see a blank page. Further inspection yields that there are several blocks with RGB background colors of either rgb(255, 255, 254) or rgb(255, 255, 255). Since we can't differentiate these values with our own eyes, we replace the 255,255,254 values with 0,0,0 - the color black: Opening this new HTML page, test2.html, we get a QR code: Decoding this QR Code with an online tool yields the flag, <REDACTED_HASH>.

## Concept

by polym Opening the test.html file with a web-browser of your choice, we see a blank page. Further inspection yields that there are several blocks with RGB background colors of either rgb(255, 255, 254) or rgb(255, 255, 255). Since we can't differentiate these values with our own eyes, we replace the 255,255,254 values with 0,0,0 - the color black: Opening this new HTML page, test2.html, we get a QR code: Decoding this QR Code with an online tool yields the flag, <REDACTED_HASH>.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: Put on your reading glasses and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

by polym Opening the test.html file with a web-browser of your choice, we see a blank page. Further inspection yields that there are several blocks with RGB background colors of either rgb(255, 255, 254) or rgb(255, 255, 255). Since we can't differentiate these values with our own eyes, we replace the 255,255,254 values with 0,0,0 - the color black: Opening this new HTML page, test2.html, we get a QR code: Decoding this QR Code with an online tool yields the flag, 8febb919bc0fc08e3e1108b1b6bfef3

```bash
cat test.html | sed 's/rgb(255, 255, 254)/rgb(0,0,0)/g' > test2.html
```

**Expected:** we see a blank page.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/stegano/put_on_your_reading_glasses/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/stegano/put_on_your_reading_glasses/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
