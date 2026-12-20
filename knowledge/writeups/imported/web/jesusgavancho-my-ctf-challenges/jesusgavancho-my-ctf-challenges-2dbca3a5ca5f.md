# fetch-box

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5E358A220E2A8F6A`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202412_ASIS_CTF_Finals_2024/web/fetch-box/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202412_ASIS_CTF_Finals_2024/web/fetch-box/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

A client-side sandbox challenge! Challenge: http://fetch-box.asisctf.com:3000 Admin bot: http://fetch-box.asisctf.com:1337

## Concept

A client-side sandbox challenge! Challenge: http://fetch-box.asisctf.com:3000 Admin bot: http://fetch-box.asisctf.com:1337

## Objective

Reproduce the documented solution for AlpacaMark and recover the flag.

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
cd challenge
docker compose up
```

### analysis: Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it --rm \
    -e BOT_BASE_URL=http://localhost:1337 \
    -e WEB_BASE_URL=http://localhost:1337 \
    -e CONNECTBACK_URL=http://attacker.example.com \
    -p 8080:8080 --network=host \
    (docker build -q ./solution)
```

### analysis: Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it --rm \
    -e BOT_BASE_URL=http://localhost:1337 \
    -e CONNECTBACK_URL=http://attacker.example.com \
    -p 8080:8080 --network=host \
    (docker build -q ./solution)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202412_ASIS_CTF_Finals_2024/web/fetch-box/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202412_ASIS_CTF_Finals_2024/web/fetch-box/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202412_ASIS_CTF_Finals_2024/web/fire-leak/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202505_AlpacaHack_Round_11/web/alpaca-mark/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202509_ASIS_CTF_Quals_2025/web/pure-leak/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
