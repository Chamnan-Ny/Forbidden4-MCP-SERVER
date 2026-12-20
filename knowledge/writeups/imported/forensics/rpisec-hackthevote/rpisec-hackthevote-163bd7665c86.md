# Lockpicking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B6C76A743EF02737`
> Repository: RPISEC/HackTheVote
> Original path: 2016/forensics/lockpicking/sol/README.md
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/forensics/lockpicking/sol/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2016
**Difficulty:** 

## Description

There are a total of 3 files you need from lockpick.png like this: Only the 2 pngs can be found with a file carver (e.g. foremost), the 7z has to be found manually because the first byte was changed ('7' -> '8'). This isn't too difficult to find, you might notice that the two pngs extracted by a carver are way off the total file size.

## Concept

There are a total of 3 files you need from lockpick.png like this: Only the 2 pngs can be found with a file carver (e.g. foremost), the 7z has to be found manually because the first byte was changed ('7' -> '8'). This isn't too difficult to find, you might notice that the two pngs extracted by a carver are way off the total file size.

## Objective

Reproduce the documented solution for Lockpicking and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Separating files
- S3CR3T

## Tools

file, foremost

## Phases

### analysis: Separating files

There are a total of 3 files you need from lockpick.png like this: Only the 2 pngs can be found with a file carver (e.g. foremost), the 7z has to be found manually because the first byte was changed ('7' -> '8'). This isn't too difficult to find, you might notice that the two pngs extracted by a carver are way off the total file size.

**Expected:** [lockpick png (visible)][7z archive][keys png]

### analysis: S3CR3T

You extract it out, and you get S3CR3T, which turns out to be an mp4. You can watch it, I tried to make it entertaining, but it's not necessary. This is the fun part, this mp4 is actually a hybrid mp4 / truecrypt volume. Truecrypt is able to recognize this like any other volume, but you have to use the picture of keys as the keyfile, there is no password. Inside the volume is flag.txt, and you get the flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2016/forensics/lockpicking/sol/README.md`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/forensics/lockpicking/sol/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
