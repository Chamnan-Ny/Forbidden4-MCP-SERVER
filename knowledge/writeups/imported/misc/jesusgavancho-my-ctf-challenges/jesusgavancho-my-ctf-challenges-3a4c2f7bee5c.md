# whitespace.js

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4022970365ABFE6A`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202312_SECCON_CTF_2023_Finals/misc/whitespace-js/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202312_SECCON_CTF_2023_Finals/misc/whitespace-js/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

Don't worry, this is not an esolang challenge. Challenge: https://whitespace-js.{int,dom}.seccon.games:3000

## Concept

Don't worry, this is not an esolang challenge. Challenge: https://whitespace-js.{int,dom}.seccon.games:3000

## Objective

Reproduce the documented solution for whitespace.js and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Usage (command 2)

## Tools

docker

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
docker run -it --rm \
    -e WEB_BASE_URL=http://localhost:3000 \
    --network=host \
    (docker build -q ./solver)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202312_SECCON_CTF_2023_Finals/misc/whitespace-js/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202312_SECCON_CTF_2023_Finals/misc/whitespace-js/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
