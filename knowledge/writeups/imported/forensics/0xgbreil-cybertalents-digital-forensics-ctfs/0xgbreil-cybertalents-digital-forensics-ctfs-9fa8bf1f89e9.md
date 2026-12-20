# squirrel - Digital Forensics Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D212F2B0D1A328B7`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/squirrel/squirrel.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/squirrel/squirrel.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

an image tells a story, try to discover more details.

## Concept

an image tells a story, try to discover more details.

## Objective

Reproduce the documented solution for squirrel - Digital Forensics Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Downloading the File
- Inspecting the Image
- Cracking the ZIP Password
- Fixing the JPEG Header

## Tools

strings, file

## Phases

### analysis: Downloading the File

The provided download link contains a ZIP file with the squirrel image. After downloading it, the archive was extracted using:

```bash
unzip squirrel.zip
```

### analysis: Inspecting the Image

Next, I used the strings command to search for readable information inside the image: The output contained a MediaFire link pointing to another ZIP file named iamnotreal.zip.

```bash
strings squirrel.jpg | less
```

**Expected:** output contained a MediaFire link pointing to another ZIP file named iamnotreal.

### analysis: Cracking the ZIP Password

The iamnotreal.zip file was password-protected, so I used fcrackzip with the rockyou.txt wordlist: The password was found to be:

```bash
fcrackzip -u -D -p /usr/share/wordlists/rockyou.txt iamnotreal.zip
```

**Expected:** squirrel07

### analysis: Fixing the JPEG Header

Using a hex editor (ghex), the incorrect header was replaced with the standard JPEG signature:

**Expected:** FF D8 FF E0

### exploitation: Decoding the Hidden Data

The recovered data was encoded using Base32. It was decoded using:

```bash
echo MZWGCZ33IV3DC3C7KM4XK2LSOIZWY6T5 | base32 -d
```

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/squirrel/squirrel.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/squirrel/squirrel.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
