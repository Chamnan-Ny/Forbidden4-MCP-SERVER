# Challenge 1: The Postcard from the Zodiac - Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3649418E4ECE5662`
> Repository: securinets-enit/cat-the-flag2
> Original path: Forensics/challenge1_the_postcard/WRITEUP.md
> Source: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge1_the_postcard/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Flag: <REDACTED_FLAG> The flag emphasizes that metadata can reveal hidden information, fitting the challenge theme perfectly.

## Concept

The challenge provides a single file: postcard.jpg This is a postcard image from Tunisia that appears to be a normal tourist postcard at first glance.

## Objective

Flag: <REDACTED_FLAG> The flag emphasizes that metadata can reveal hidden information, fitting the challenge theme perfectly.

## Prerequisites

- 1. ExifTool - For metadata analysis 2. Steghide - For steganography extraction 3. Image Viewer - To examine the extracted content

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Metadata Examination
- Step 3: Steganography Extraction
- Step 5: Bonus Discovery

## Tools

file, exiftool, steghide

## Phases

### analysis: Step 2: Metadata Examination

The first clue is in the challenge description: "Check the metadata carefully - every field might hold a clue" Using ExifTool to examine the metadata: Key Metadata Fields Found: Artist: "The Zodiac" Copyright: "Gorjeni Investigation Unit" UserComment: "Tr4cK_Th3_Tr41l" ⭐ This is the password! XPComment: "Tr4cK_Th3_Tr41l" GPS Coordinates: 36.8065°N, 10.1815°E (Tunis, Tunisia) DateTime: 2025:01:15 14:30:00

```bash
exiftool postcard.jpg
```

### exfiltration: Step 3: Steganography Extraction

The password "Tr4cK_Th3_Tr41l" is used with Steghide to extract hidden content: This extracts a hidden file: Zodiac.jpg

```bash
steghide extract -sf postcard.jpg -p "Tr4cK_Th3_Tr41l"
```

### recon: Step 5: Bonus Discovery

For the next challenge, players should examine the metadata of the extracted Zodiac.jpg: Hidden Clue Found: UserComment: "https://pastebin.com/6KRtTQVP" XPComment: "https://pastebin.com/6KRtTQVP" This pastebin link contains the password for the next challenge's zip file: P4cK3t_N1nj4

```bash
exiftool Zodiac_small.jpg
```

## Source

- Repository: `securinets-enit/cat-the-flag2`
- Path: `Forensics/challenge1_the_postcard/WRITEUP.md`
- Commit: `22fb103b385190753c137f65dfa70cc1ebae7a4a`
- URL: https://github.com/securinets-enit/cat-the-flag2/blob/22fb103b385190753c137f65dfa70cc1ebae7a4a/Forensics/challenge1_the_postcard/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
