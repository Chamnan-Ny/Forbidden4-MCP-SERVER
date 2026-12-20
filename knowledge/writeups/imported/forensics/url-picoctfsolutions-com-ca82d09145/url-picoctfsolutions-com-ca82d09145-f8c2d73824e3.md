# What Lies Within picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40B97271E456BCB7`
> Repository: url/picoctfsolutions-com-ca82d09145
> Original path: https://picoctfsolutions.com/picoctf-2019-what-lies-within
> Source: https://picoctfsolutions.com/picoctf-2019-what-lies-within
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

There's something in the building. Can you retrieve the flag? Download buildings.png. Setup Download buildings.png from the challenge page. Install zsteg: gem install zsteg

## Concept

There's something in the building. Can you retrieve the flag? Download buildings.png. Setup Download buildings.png from the challenge page. Install zsteg: gem install zsteg

## Objective

Reproduce the documented solution for What Lies Within picoCTF 2019 Solution and recover the flag.

## Prerequisites

- Image Metadata ViewerRead EXIF, XMP, JPEG comments, and PNG tEXt / iTXt / zTXt chunks from images entirely in the browser. Highlights flag-like values. Strings ExtractorPull printable text from any binary, library, or image. ASCII and UTF-16 detection, configurable minimum length, flag-like highlight, no command line needed.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, binwalk, steghide, zsteg

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. Not sure which steganography tool to reach for? Introduction to Steganography Tools covers zsteg (used here), steghide, stegcracker, binwalk, and Stegsolve. 1. Step 1Run zsteg to detect LSB steganographyObservationThe challenge is a PNG called buildings.png with a hint that something is hidden inside. That reads as LSB steganography, and zsteg is the tool built for pulling bit-plane data out of PNGs.zsteg aut

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-ca82d09145`
- Path: `https://picoctfsolutions.com/picoctf-2019-what-lies-within`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-what-lies-within

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
