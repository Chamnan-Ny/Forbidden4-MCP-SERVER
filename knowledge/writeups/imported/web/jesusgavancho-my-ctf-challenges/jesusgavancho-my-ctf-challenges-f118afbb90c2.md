# framed-xss

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AADCEB983A54207B`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202512_SECCON_CTF_14_Quals/web/framed-xss/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202512_SECCON_CTF_14_Quals/web/framed-xss/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

In CTFs, "impossible" means "possible". Challenge: http://impossible-leak.seccon.games:3000 Admin bot: http://impossible-leak.seccon.games:1337

## Concept

In CTFs, "impossible" means "possible". Challenge: http://impossible-leak.seccon.games:3000 Admin bot: http://impossible-leak.seccon.games:1337

## Objective

Reproduce the documented solution for impossible-leak and recover the flag.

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
- Path: `challenges/202512_SECCON_CTF_14_Quals/web/framed-xss/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202512_SECCON_CTF_14_Quals/web/framed-xss/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202512_SECCON_CTF_14_Quals/web/impossible-leak/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202603_SECCON_CTF_14_Finals/web/domdomdom/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
