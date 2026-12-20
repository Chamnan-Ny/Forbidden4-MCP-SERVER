# deploy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-316024C838CCAB73`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/RCTF/2022/pwn/picStore/deploy.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RCTF/2022/pwn/picStore/deploy.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

pub_port Replace with the port you want to open to players

## Concept

pub_port Replace with the port you want to open to players

## Objective

Reproduce the documented solution for deploy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker build -t "picstore" .
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run -d -p "0.0.0.0:3498:8888" -h "re_picstore" --name="re_picstore" re_picstore
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/RCTF/2022/pwn/picStore/deploy.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RCTF/2022/pwn/picStore/deploy.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
