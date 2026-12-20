# So Meta picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFA15671810E4012`
> Repository: url/picoctfsolutions-com-3fd05b7e3a
> Original path: https://picoctfsolutions.com/picoctf-2019-so-meta
> Source: https://picoctfsolutions.com/picoctf-2019-so-meta
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

Find the flag in this picture's metadata. Download pico_img.png. Setup Download pico_img.png from the challenge page. Install exiftool if not already present: sudo apt install libimage-exiftool-perl

## Concept

Find the flag in this picture's metadata. Download pico_img.png. Setup Download pico_img.png from the challenge page. Install exiftool if not already present: sudo apt install libimage-exiftool-perl

## Objective

Reproduce the documented solution for So Meta picoCTF 2019 Solution and recover the flag.

## Prerequisites

- Image Metadata ViewerRead EXIF, XMP, JPEG comments, and PNG tEXt / iTXt / zTXt chunks from images entirely in the browser. Highlights flag-like values.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, exiftool, steghide

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Read all EXIF metadata fieldsObservationThe description says the flag is in the picture's metadata, and the name 'So Meta' says it again. exiftool dumps every EXIF field, so the flag should be sitting in one of them.exiftool reads all metadata embedded in an image file - EXIF, IPTC, XMP, and more. The flag is stored in the Artist field. Running exiftool on the image prints every field; scan the outpu

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-3fd05b7e3a`
- Path: `https://picoctfsolutions.com/picoctf-2019-so-meta`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-so-meta

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
