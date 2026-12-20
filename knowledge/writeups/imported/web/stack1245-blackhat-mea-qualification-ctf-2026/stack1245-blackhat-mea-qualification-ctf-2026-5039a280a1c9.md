# Huddle

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C8A9DF92A5FABC78`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: web/Huddle/writeup/en.md
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Huddle/writeup/en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

This web challenge chains a prefix-MAC length extension with a QuickTime external data reference to read a server file.

## Concept

The token hash construction and thumbnail-processing pipeline were confirmed from the original analysis. Request construction, video upload, and JPEG decoding remain in one solver.

## Objective

Reproduce the documented solution for Huddle and recover the flag.

## Prerequisites

- The token hash construction and thumbnail-processing pipeline were confirmed from the original analysis. Request construction, video upload, and JPEG decoding remain in one solver.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Core Analysis
- Solution and Reproduction
- Result

## Tools

python, file

## Phases

### analysis: Core Analysis

A SHA-256 length extension using the secret length enables owner privileges and video functionality. A QuickTime file with an external data reference reads a server file as frame data, and a custom palette maps resulting pixels back to flag bytes.

**Expected:** MAC: SHA-256(secret || message)
Secret length: 12 bytes
Privilege: owner + video enabled
Container: QuickTime dref external reference
Target: /flag.txt
Decode: custom palette over JPEG

### exploitation: Solution and Reproduction

../solve.py uses the HTTP endpoint from ../instance.json to forge the token, upload the media, retrieve the thumbnail, and decode its pixels.

```bash
python solve.py
```

### analysis: Result

The result verified by the original solution was checked against the root flag file.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- The vulnerabilities play separate roles: privilege escalation and file read.
- Validating the chain stage by stage distinguishes image-compression errors from authorization failures.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `web/Huddle/writeup/en.md`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/web/Huddle/writeup/en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
