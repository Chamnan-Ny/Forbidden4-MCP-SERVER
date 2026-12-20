# pp4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B9A9EA85919965E`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202411_SECCON_CTF_13_Quals/jail/pp4/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202411_SECCON_CTF_13_Quals/jail/pp4/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

Launch a challenge server: Run the author's solver:

## Concept

Launch a challenge server: Run the author's solver:

## Objective

Reproduce the documented solution for proxy-chain and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Usage (command 2)

## Tools

netcat, docker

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
    --network=host \
    (docker build -q ./solver)
```

### analysis: Usage

Launch a challenge server: Run the author's solver:

```bash
cd challenge
docker compose up
```

### analysis: Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it \
    -e SECCON_HOST=localhost \
    -e SECCON_PORT=5000 \
    --network=host \
    (docker build -q ./solution)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202411_SECCON_CTF_13_Quals/jail/pp4/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202411_SECCON_CTF_13_Quals/jail/pp4/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202512_SECCON_CTF_14_Quals/jail/excepython/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202512_SECCON_CTF_14_Quals/jail/proxy-chain/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202603_SECCON_CTF_14_Finals/jail/increasing/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
