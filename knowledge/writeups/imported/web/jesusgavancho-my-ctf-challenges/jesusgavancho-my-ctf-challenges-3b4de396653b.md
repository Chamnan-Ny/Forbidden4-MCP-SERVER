# AlpacaMark Revenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AE47B92538BFBB3`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202505_AlpacaHack_Round_11/web/alpaca-mark-revenge/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202505_AlpacaHack_Round_11/web/alpaca-mark-revenge/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

:alpaca: -> 🦙 Note: This is a fixed challenge of AlpacaMark in Round 11.

## Concept

:alpaca: -> 🦙 Note: This is a fixed challenge of AlpacaMark in Round 11.

## Objective

Reproduce the documented solution for AlpacaMark Revenge and recover the flag.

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
    -e CONNECTBACK_URL=http://attacker.example.com \
    -p 8080:8080 --network=host \
    (docker build -q ./solution)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202505_AlpacaHack_Round_11/web/alpaca-mark-revenge/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202505_AlpacaHack_Round_11/web/alpaca-mark-revenge/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202505_AlpacaHack_Round_11/web/redirector/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
