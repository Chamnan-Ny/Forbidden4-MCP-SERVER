# v8box

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0856934AFFB12AE8`
> Repository: google/google-ctf
> Original path: 2023/quals/sandbox-v8box/attachments/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/sandbox-v8box/attachments/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2023
**Difficulty:** 

## Description

There is also a Dockerfile that reproduces the remote environment:

## Concept

There is also a Dockerfile that reproduces the remote environment:

## Objective

Reproduce the documented solution for v8box and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to run
- How to run (command 2)

## Tools

netcat, docker

## Phases

### analysis: How to run

There is also a Dockerfile that reproduces the remote environment:

```bash
./d8 pwn.js
```

### analysis: How to run (command 2)

There is also a Dockerfile that reproduces the remote environment:

```bash
docker build -t v8box .
docker run -p 1337:1337 v8box
nc localhost 1337
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/sandbox-v8box/attachments/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/sandbox-v8box/attachments/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
