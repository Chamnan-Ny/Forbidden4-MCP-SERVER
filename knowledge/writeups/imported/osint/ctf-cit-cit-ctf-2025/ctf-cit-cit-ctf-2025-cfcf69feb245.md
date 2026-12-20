# Apizza

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DF7167CE060BB8F`
> Repository: ctf-cit/CIT-CTF-2025
> Original path: osint/apizza/apizza.md
> Source: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/osint/apizza/apizza.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** CIT CTF 2025
**Difficulty:** 

## Description

The picture is a Google Earth screenshot of Frank Pepe's Pizza in New Haven. However, running exiftool against the image reveals a set of coordinates that lead to the Skull and Bones secret society building in New Haven which was the flag. Note that the flag had a few acceptable formats which were not listed below.

## Concept

The picture is a Google Earth screenshot of Frank Pepe's Pizza in New Haven. However, running exiftool against the image reveals a set of coordinates that lead to the Skull and Bones secret society building in New Haven which was the flag. Note that the flag had a few acceptable formats which were not listed below.

## Objective

Reproduce the documented solution for Apizza and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

exiftool

## Phases

### exploitation: Solution

The picture is a Google Earth screenshot of Frank Pepe's Pizza in New Haven. However, running exiftool against the image reveals a set of coordinates that lead to the Skull and Bones secret society building in New Haven which was the flag. Note that the flag had a few acceptable formats which were not listed below.

**Expected:** GPS Latitude                    : 41 deg 18' 29.88" N
GPS Longitude                   : 72 deg 55' 48.00" W
GPS Position                    : 41 deg 18' 29.88" N, 72 deg 55' 48.00" W

## Source

- Repository: `ctf-cit/CIT-CTF-2025`
- Path: `osint/apizza/apizza.md`
- Commit: `99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f`
- URL: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/osint/apizza/apizza.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
