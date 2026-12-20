# dark-note

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B264900C67699AF0`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202302_SECCON_CTF_2022_Finals/web/dark-note/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202302_SECCON_CTF_2022_Finals/web/dark-note/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

I created an incredibly blazing-fast note application! Instancer: Note: The instancer has no bugs or vulnerabilities (at least in my intended solution).

## Concept

I created an incredibly blazing-fast note application! Instancer: Note: The instancer has no bugs or vulnerabilities (at least in my intended solution).

## Objective

Reproduce the documented solution for dark-note and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Usage (command 2)

## Tools

netcat, docker

## Phases

### analysis: Usage

Launch a challenge server: Run the author's solver: where http://attacker.example.com is an origin forwarded to http://localhost:8080.

```bash
cd build
docker compose up
```

### analysis: Usage (command 2)

Launch a challenge server: Run the author's solver: where http://attacker.example.com is an origin forwarded to http://localhost:8080.

```bash
docker run -it \
    -e SECCON_HOST=localhost \
    -e SECCON_PORT=1337 \
    -e ATTACK_BASE_URL=http://attacker.example.com \
    -p 8080:8080 --network=host \
    (docker build -q ./solver)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202302_SECCON_CTF_2022_Finals/web/dark-note/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202302_SECCON_CTF_2022_Finals/web/dark-note/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
