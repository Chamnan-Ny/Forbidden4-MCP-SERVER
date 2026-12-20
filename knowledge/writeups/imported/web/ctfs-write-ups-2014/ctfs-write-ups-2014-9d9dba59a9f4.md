# Hack.lu CTF 2014: ImageUpload

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0244A2573E138AEE`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/imageupload/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/imageupload/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

As stated in the challenge description, the site at allows image uploads. There is also a login form, but since we don’t have an account, let’s ignore that for now. Some trial and error reveals that only JPEGs are accepted. Any image you upload gets some effects applied to it to make it look like a Wild Western ‘Wanted’ poster: The text on the image “Dr. Evil” reflects the original image’s Artist EXIF tag. Below the image, the original Width, Height, Author (i.e. Artist), Manufacturer (i.e. Make), and Model EXIF tags are shown. Let’s inject some interesting values there: Uploading this image lists the Manufacturer as foo, and uses the result of SELECT VERSION() as the next value in the query

## Concept

As stated in the challenge description, the site at allows image uploads. There is also a login form, but since we don’t have an account, let’s ignore that for now. Some trial and error reveals that only JPEGs are accepted. Any image you upload gets some effects applied to it to make it look like a Wild Western ‘Wanted’ poster: The text on the image “Dr. Evil” reflects the original image’s Artist EXIF tag. Below the image, the original Width, Height, Author (i.e. Artist), Manufacturer (i.e. Make), and Model EXIF tags are shown. Let’s inject some interesting values there: Uploading this image lists the Manufacturer as foo, and uses the result of SELECT VERSION() as the next value in the query

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: ImageUpload and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

exiftool

## Phases

### analysis: Write-up

As stated in the challenge description, the site at allows image uploads. There is also a login form, but since we don’t have an account, let’s ignore that for now. Some trial and error reveals that only JPEGs are accepted. Any image you upload gets some effects applied to it to make it look like a Wild Western ‘Wanted’ poster: The text on the image “Dr. Evil” reflects the original image’s Artist EXIF tag. Below the image, the original Width, Height, Author (i.e. Artist), Manufacturer (i.e. Make

```bash
exiftool -Make="foo', (SELECT VERSION())) -- -" image.jpg
```

**Expected:** reveals that only JPEGs are accepted.

### analysis: Write-up (command 2)

As stated in the challenge description, the site at allows image uploads. There is also a login form, but since we don’t have an account, let’s ignore that for now. Some trial and error reveals that only JPEGs are accepted. Any image you upload gets some effects applied to it to make it look like a Wild Western ‘Wanted’ poster: The text on the image “Dr. Evil” reflects the original image’s Artist EXIF tag. Below the image, the original Width, Height, Author (i.e. Artist), Manufacturer (i.e. Make

```bash
exiftool -Make="foo', (SELECT GROUP_CONCAT(table_name) FROM information_schema.tables WHERE table_schema=DATABASE())) -- -" image.jpg
```

**Expected:** reveals that only JPEGs are accepted.

### analysis: Write-up (command 3)

As stated in the challenge description, the site at allows image uploads. There is also a login form, but since we don’t have an account, let’s ignore that for now. Some trial and error reveals that only JPEGs are accepted. Any image you upload gets some effects applied to it to make it look like a Wild Western ‘Wanted’ poster: The text on the image “Dr. Evil” reflects the original image’s Artist EXIF tag. Below the image, the original Width, Height, Author (i.e. Artist), Manufacturer (i.e. Make

```bash
exiftool -Make="foo', (SELECT GROUP_CONCAT(column_name) FROM information_schema.columns WHERE table_name='users')) -- -" image.jpg
```

**Expected:** reveals that only JPEGs are accepted.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/imageupload/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/imageupload/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
