# txtchecker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11D889A5AE391177`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202211_SECCON_CTF_2022_Quals/misc/txtchecker/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202211_SECCON_CTF_2022_Quals/misc/txtchecker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

I'm creating a text file checker. It still in the process of implementation...

## Concept

I'm creating a text file checker. It still in the process of implementation...

## Objective

Reproduce the documented solution for txtchecker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Usage (command 2)

## Tools

file, docker

## Phases

### analysis: Usage

Launch a challenge server: Run the author's solver:

```bash
cd build
docker compose up
```

### analysis: Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it \
    -e SECCON_HOST=localhost \
    -e SECCON_PORT=2022 \
    --network=host \
    (docker build -q ./solver)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202211_SECCON_CTF_2022_Quals/misc/txtchecker/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202211_SECCON_CTF_2022_Quals/misc/txtchecker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
