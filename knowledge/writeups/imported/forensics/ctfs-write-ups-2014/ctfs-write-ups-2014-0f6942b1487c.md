# ECTF 2014: Pixel Princess

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E16D9EE767A9010B`
> Repository: ctfs/write-ups-2014
> Original path: ectf-2014/pixel-princess/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ectf-2014/pixel-princess/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Ectf 2014
**Difficulty:** 

## Description

First we ran the file command on the given zip which showed that the zip is a gzip compressed data. Running provides us with an image bowser.jpg Running strings on the jpg file shows there is a file zipped in image This gives a clue that image file MarioCastle.jpg compressed in bowser.jpg file might contain flag. Running unzip command on bowser.jpg inflates the MarioCastle.jpg file. This first indicates that MarioCastle.jpg is also a zip file with password, but that leads to nothing. So another option is to use steghide Running and entering password for MarioCaste.jpg returns nothing, so we tried steghide on original image bowser.jpg which works :) and gives a tar.gz file, which we extarct t

## Concept

First we ran the file command on the given zip which showed that the zip is a gzip compressed data. Running provides us with an image bowser.jpg Running strings on the jpg file shows there is a file zipped in image This gives a clue that image file MarioCastle.jpg compressed in bowser.jpg file might contain flag. Running unzip command on bowser.jpg inflates the MarioCastle.jpg file. This first indicates that MarioCastle.jpg is also a zip file with password, but that leads to nothing. So another option is to use steghide Running and entering password for MarioCaste.jpg returns nothing, so we tried steghide on original image bowser.jpg which works :) and gives a tar.gz file, which we extarct t

## Objective

Reproduce the documented solution for ECTF 2014: Pixel Princess and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

strings, file, steghide

## Phases

### analysis: Write-up

First we ran the file command on the given zip which showed that the zip is a gzip compressed data. Running provides us with an image bowser.jpg Running strings on the jpg file shows there is a file zipped in image This gives a clue that image file MarioCastle.jpg compressed in bowser.jpg file might contain flag. Running unzip command on bowser.jpg inflates the MarioCastle.jpg file. This first indicates that MarioCastle.jpg is also a zip file with password, but that leads to nothing. So another

```bash
file bowser.tar.gz
bowser.tar.gz: gzip compressed data, from Unix, last modified: Thu Oct 16 04:54:39 2014
```

**Expected:** showed that the zip is a gzip compressed data.

### analysis: Write-up (command 2)

First we ran the file command on the given zip which showed that the zip is a gzip compressed data. Running provides us with an image bowser.jpg Running strings on the jpg file shows there is a file zipped in image This gives a clue that image file MarioCastle.jpg compressed in bowser.jpg file might contain flag. Running unzip command on bowser.jpg inflates the MarioCastle.jpg file. This first indicates that MarioCastle.jpg is also a zip file with password, but that leads to nothing. So another

```bash
tar -xzvf bowser.tar.gz
```

**Expected:** showed that the zip is a gzip compressed data.

### analysis: Write-up (command 3)

First we ran the file command on the given zip which showed that the zip is a gzip compressed data. Running provides us with an image bowser.jpg Running strings on the jpg file shows there is a file zipped in image This gives a clue that image file MarioCastle.jpg compressed in bowser.jpg file might contain flag. Running unzip command on bowser.jpg inflates the MarioCastle.jpg file. This first indicates that MarioCastle.jpg is also a zip file with password, but that leads to nothing. So another

```bash
strings bowser.jpg
.
.
.
MarioCastle.jpgUT
>Tux
```

**Expected:** showed that the zip is a gzip compressed data.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ectf-2014/pixel-princess/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ectf-2014/pixel-princess/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
