# SheHacksKE KCA Intervarsity CTF — 2022 Write up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A83EF61F2E888FDC`
> Repository: url/d-c4ptain-github-io-d663109cbb
> Original path: https://d-c4ptain.github.io/posts/shehacks-intervarsity/
> Source: https://d-c4ptain.github.io/posts/shehacks-intervarsity/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `malware_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Given a SHA256 hash of a malicious office document, What’s the name of the ransomware behind the Malicious Office Document? https://cdn-images-1.medium.com/max/2000/1*q8uUj_15V677nDChFy1mcA.png This was pretty easy.

## Concept

Given a SHA256 hash of a malicious office document, What’s the name of the ransomware behind the Malicious Office Document? https://cdn-images-1.medium.com/max/2000/1*q8uUj_15V677nDChFy1mcA.png This was pretty easy.

## Objective

Reproduce the documented solution for SheHacksKE KCA Intervarsity CTF — 2022 Write up and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, exiftool, cyberchef, dig

## Phases

### exploitation: Solution

I ran strings on the file and found a base64 string. https://cdn-images-1.medium.com/max/2000/1*GHYDRC3A-LNJ6G1Eq-95bg.png https://cdn-images-1.medium.com/max/2000/1*HnJD5_AZfF04r2MQQzhNag.png I decoded the base64 string to get the flag. https://cdn-images-1.medium.com/max/2000/1*xyVYIdzOd3uGoityyVuFgQ.png <REDACTED_FLAG> Similarly: Uploading the file at cyberchef also revealed the base64 without any recipe. https://cdn-images-1.medium.com/max/2712/1*Hh81xDWr9XZ0uRJfEms3cA.png*Go

**Expected:** revealed the base64 without any recipe.

## Source

- Repository: `url/d-c4ptain-github-io-d663109cbb`
- Path: `https://d-c4ptain.github.io/posts/shehacks-intervarsity/`
- Commit: ``
- URL: https://d-c4ptain.github.io/posts/shehacks-intervarsity/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
