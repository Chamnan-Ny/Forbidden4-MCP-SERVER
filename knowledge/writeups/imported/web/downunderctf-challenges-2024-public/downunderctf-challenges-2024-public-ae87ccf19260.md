# Part 1: Bypass the Signature Verification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE936DB70CEB4B57`
> Repository: downunderctf/Challenges_2024_Public
> Original path: web/prisoner-processor/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/web/prisoner-processor/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Challenges 2024 Public
**Difficulty:** 

## Description

prisoner processor ============ The goal of the challenge is to get RCE (based on the suid getflag program). There are multiple parts that needed to be completed to solve this challenge.

## Concept

prisoner processor ============ The goal of the challenge is to get RCE (based on the suid getflag program). There are multiple parts that needed to be completed to solve this challenge.

## Objective

Reproduce the documented solution for Part 1: Bypass the Signature Verification and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Crash `hono/bodyLimit` By Phat File
- Crash `hono/bodyLimit` By Phat File (command 2)

## Tools

curl, strings, file

## Phases

### analysis: Crash `hono/bodyLimit` By Phat File

hono/bodyLimit crashes if it is trying process a large malformed JSON request. An exception is raised by the hono validator if the file is malformed JSON. However, if you upload a *phat* file (like stream /dev/urandom phat), the app would crash with the following error message. The following curl command would crash the app for you.

Documented artifact:
1 | (function (controller, error) {"use strict";
                        ^
TypeError: undefined is not an object
      at readableStreamDefaultControllerError (:1:21)

### analysis: Crash `hono/bodyLimit` By Phat File (command 2)

hono/bodyLimit crashes if it is trying process a large malformed JSON request. An exception is raised by the hono validator if the file is malformed JSON. However, if you upload a *phat* file (like stream /dev/urandom phat), the app would crash with the following error message. The following curl command would crash the app for you.

```bash
curl -F 'file=@/dev/urandom' -H 'Content-Type: application/json' -X POST http://localhost:3000/convert-to-yaml
```

## Source

- Repository: `downunderctf/Challenges_2024_Public`
- Path: `web/prisoner-processor/solve/WRITEUP.md`
- Commit: `f2797a33d8f5851508f37e854afceedf85eee8a3`
- URL: https://github.com/downunderctf/Challenges_2024_Public/blob/f2797a33d8f5851508f37e854afceedf85eee8a3/web/prisoner-processor/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
