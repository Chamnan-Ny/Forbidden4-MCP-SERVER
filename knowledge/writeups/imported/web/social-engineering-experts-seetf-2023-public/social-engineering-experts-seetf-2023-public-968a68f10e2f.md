# File Uploader 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C3C7C4E5348E6A3F`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/web/file-uploader-1/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/file-uploader-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

A place where you can upload files? But there are so many strict filters!!! How can you possibly bypass them?? Note: On remote, files are cleaned up every minute.

## Concept

A place where you can upload files? But there are so many strict filters!!! How can you possibly bypass them?? Note: On remote, files are cleaned up every minute.

## Objective

Reproduce the documented solution for File Uploader 1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1:
- Step 3:

## Tools

python, file, docker

## Phases

### analysis: Step 1:

Upload a file named sol.png, containing the following lines:

Documented artifact:
f = open("flag.txt", "r")
print(f.read())

### analysis: Step 3:

Copy the string in browser and run the following in python interactive console

Documented artifact:
a = """broswer string"""
b = a.split(", ")
b.index("")-->returns 394

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/web/file-uploader-1/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/web/file-uploader-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
