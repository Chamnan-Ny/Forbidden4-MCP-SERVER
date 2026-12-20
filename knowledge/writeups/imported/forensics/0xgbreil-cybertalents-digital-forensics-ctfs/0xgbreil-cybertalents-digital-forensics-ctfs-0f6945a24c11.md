# I Love Images — CyberTalents Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07B139A4E5DF6AC9`
> Repository: 0xgbreil/CyberTalents-Digital-Forensics-CTFs
> Original path: Easy/I love images/I love images.md
> Source: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/I%20love%20images/I%20love%20images.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CyberTalents Digital Forensics CTFs
**Difficulty:** 

## Description

A hacker left us something that allows us to track him in this image. Can you find it? Challenge: I love images Category: Digital Forensics Difficulty: Easy

## Concept

A hacker left us something that allows us to track him in this image. Can you find it? Challenge: I love images Category: Digital Forensics Difficulty: Easy

## Objective

Reproduce the documented solution for I Love Images — CyberTalents Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

wget, strings, file, exiftool

## Phases

### exploitation: Solution

First, we download the image using wget: Before analyzing the image, we can use the file command to identify its type: The output confirms that it is a PNG image. I tried extracting metadata using exif and exiftool, but I didn't find anything useful. So, I moved on to using strings to search for readable text inside the image: This revealed an interesting string at the end of the file: The string looks encoded, so I tried decoding it using Base64, but it didn't produce the expected result. After

```bash
wget https://dr-hubchallenges.s3.us-west-2.amazonaws.com/godot.png
```

**Expected:** output confirms that it is a PNG image.

### exploitation: Solution (command 2)

First, we download the image using wget: Before analyzing the image, we can use the file command to identify its type: The output confirms that it is a PNG image. I tried extracting metadata using exif and exiftool, but I didn't find anything useful. So, I moved on to using strings to search for readable text inside the image: This revealed an interesting string at the end of the file: The string looks encoded, so I tried decoding it using Base64, but it didn't produce the expected result. After

```bash
file godot.png
```

**Expected:** output confirms that it is a PNG image.

### exploitation: Solution (command 3)

First, we download the image using wget: Before analyzing the image, we can use the file command to identify its type: The output confirms that it is a PNG image. I tried extracting metadata using exif and exiftool, but I didn't find anything useful. So, I moved on to using strings to search for readable text inside the image: This revealed an interesting string at the end of the file: The string looks encoded, so I tried decoding it using Base64, but it didn't produce the expected result. After

```bash
strings godot.png | tail -n 10
```

**Expected:** output confirms that it is a PNG image.

## Source

- Repository: `0xgbreil/CyberTalents-Digital-Forensics-CTFs`
- Path: `Easy/I love images/I love images.md`
- Commit: `9d86307210ceedcbd20c3f3e20398169e619e8bf`
- URL: https://github.com/0xgbreil/CyberTalents-Digital-Forensics-CTFs/blob/9d86307210ceedcbd20c3f3e20398169e619e8bf/Easy/I%20love%20images/I%20love%20images.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
