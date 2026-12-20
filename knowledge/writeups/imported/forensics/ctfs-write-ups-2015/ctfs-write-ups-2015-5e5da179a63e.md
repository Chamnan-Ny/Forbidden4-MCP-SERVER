# IceCTF 2015: Logoventures

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCB8828357C234EB`
> Repository: ctfs/write-ups-2015
> Original path: icectf-2015/forensics/logoventures/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/forensics/logoventures/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** IceCTF 2015
**Difficulty:** 

## Description

by polym We are given a gif: If you look long enough at this gif, you'll notice the text switching at a certain frame. We can use ImageMagick's convert tool to split the gif into its individual frames and look for unique frames: logo-1.png to logo-66.png are the same frame, which is the frame you see the longest. logo-0.png contains our flag: The flag is boy_this_goes_by_so_fast.

## Concept

by polym We are given a gif: If you look long enough at this gif, you'll notice the text switching at a certain frame. We can use ImageMagick's convert tool to split the gif into its individual frames and look for unique frames: logo-1.png to logo-66.png are the same frame, which is the frame you see the longest. logo-0.png contains our flag: The flag is boy_this_goes_by_so_fast.

## Objective

Reproduce the documented solution for IceCTF 2015: Logoventures and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Phases

### analysis: Write-up

by polym We are given a gif: If you look long enough at this gif, you'll notice the text switching at a certain frame. We can use ImageMagick's convert tool to split the gif into its individual frames and look for unique frames: logo-1.png to logo-66.png are the same frame, which is the frame you see the longest. logo-0.png contains our flag: The flag is boy_this_goes_by_so_fast.

**Expected:** $ +bash-4.3$ convert logo.gif logo.png
+bash-4.3$ md5 -r *.png | column -t | sort -k1
63356d1c04b210c9f7388e953cf7c7f7  logo-0.png
8f943d4a902e7c18bb5e4833b49292d3  logo-1.png
8f943d4a902e7c18bb5e4833b49292d3  logo-10.png
[...]
8f943d4a902e7c18bb5e4833b49292d3  logo-7.png
8f943d4a902e7c18bb5e4833b49292d3  logo-8.png
8f943d4a902e7c18bb5e4833b49292d3  logo-9.png

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `icectf-2015/forensics/logoventures/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/icectf-2015/forensics/logoventures/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
