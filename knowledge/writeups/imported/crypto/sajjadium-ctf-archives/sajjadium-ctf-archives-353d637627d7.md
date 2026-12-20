# Crypto level 2 - 1337UP LIVE CTF 2023

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A46F131D38068672`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/1337UP/2023/crypto/Share_It_2/Readme.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/1337UP/2023/crypto/Share_It_2/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

I heard some people were able to tamper with the IV, so I removed it from the cookie. I even did some debug testing and discovered that even if the IV could be modified it is not enough to set the admin attribute of the new tokens!

## Concept

I heard some people were able to tamper with the IV, so I removed it from the cookie. I even did some debug testing and discovered that even if the IV could be modified it is not enough to set the admin attribute of the new tokens!

## Objective

Reproduce the documented solution for Crypto level 2 - 1337UP LIVE CTF 2023 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Run docker image

## Tools

docker

## Phases

### analysis: Run docker image

Replace with the host port

```bash
docker run -dp :5000 -e FLAG='<REDACTED_FLAG>' share-it-2
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/1337UP/2023/crypto/Share_It_2/Readme.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/1337UP/2023/crypto/Share_It_2/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
