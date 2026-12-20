# lsb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A410ACD48DBA9533`
> Repository: securinets-insat/Friendly-CTF-2024
> Original path: Forensics/lsb/readme.md
> Source: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/lsb/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Friendly CTF 2024
**Difficulty:** 

## Description

Guess what? This JPEG isn’t just a pretty picture. Dive into the pixel party and extract the hidden flag. The smallest details hold the biggest secrets! 🤫🔍

## Concept

Guess what? This JPEG isn’t just a pretty picture. Dive into the pixel party and extract the hidden flag. The smallest details hold the biggest secrets! 🤫🔍

## Objective

Reproduce the documented solution for lsb and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, zsteg

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
╰─➤  zsteg output.png                               
imagedata           .. text: "+/CFJ$()"
b1,r,lsb,xy         .. text: "{Z=V^rw5S;BW,/"
b1,rgb,lsb,xy       .. text: "<REDACTED_FLAG> Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since the 1500s, when an unknown printer took a galley of type and scrambled it to make "
b3,bgr,msb,xy       .. file: zlib compressed data
b4,r,lsb,xy         .. text: "3DTDUDEET"
b4,g,lsb,xy         .. text: "gvfwwffwwffwwf"
b4,b,lsb,xy         .. text: "TDEDUD##2##\"TDU\"2"
b4,rgb,lsb,xy       .. text: "Ct'bg7cgIt"
b4,bgr,lsb,xy       .. text: "sG$bg7ciG"

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
zsteg output.png -e b1,rgb,lsb,xy | head > file
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
╰─➤  echo "U2VjdXJpbmV0c3tIaWRkZW5faW5fdGhlX0xTQnN9Cg==" | base64 -d
<REDACTED_FLAG>

## Source

- Repository: `securinets-insat/Friendly-CTF-2024`
- Path: `Forensics/lsb/readme.md`
- Commit: `6535e0782a956af7a1f84f227d1c63189bc73a52`
- URL: https://github.com/securinets-insat/Friendly-CTF-2024/blob/6535e0782a956af7a1f84f227d1c63189bc73a52/Forensics/lsb/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
