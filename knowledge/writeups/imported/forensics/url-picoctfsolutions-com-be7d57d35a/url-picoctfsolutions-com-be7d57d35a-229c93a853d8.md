# Pitter, Patter, Platters picoCTF 2020 Mini-Competition Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0BD734B9BD6C0DEE`
> Repository: url/picoctfsolutions-com-be7d57d35a
> Original path: https://picoctfsolutions.com/picoctf-2020-mini-competition-pitter-patter-platters
> Source: https://picoctfsolutions.com/picoctf-2020-mini-competition-pitter-patter-platters
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

There's 'Suspicious' written all over this disk image. Find what's hidden in the slack space. Setup Download the disk image from the challenge page. On Linux: install the strings utility (usually pre-installed). On Windows: use FTK Imager.

## Concept

There's 'Suspicious' written all over this disk image. Find what's hidden in the slack space. Setup Download the disk image from the challenge page. On Linux: install the strings utility (usually pre-installed). On Windows: use FTK Imager.

## Objective

Reproduce the documented solution for Pitter, Patter, Platters picoCTF 2020 Mini-Competition Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, exiftool, volatility

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Option A: View the disk image in FTK Imager (Windows)ObservationThe description names slack space as the hiding place. That calls for a forensic tool like FTK Imager, which reads raw sector data beyond what the OS exposes through normal file access.Open FTK Imager and add the disk image as an evidence item. Navigate to the root of the file system. You will see suspicious-file.txt with the text 'nothi

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-be7d57d35a`
- Path: `https://picoctfsolutions.com/picoctf-2020-mini-competition-pitter-patter-platters`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2020-mini-competition-pitter-patter-platters

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
