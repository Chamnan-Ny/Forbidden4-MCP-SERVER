# double-parser

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C502DB135A163850`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202411_SECCON_CTF_13_Quals/web/double-parser/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202411_SECCON_CTF_13_Quals/web/double-parser/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

The trusted magic prevents XSS attacks 🧙‍♀️ Challenge: http://witchnote.{int,dom}.seccon.games:3000 Admin bot: http://witchnote.{int,dom}.seccon.games:1337

## Concept

The trusted magic prevents XSS attacks 🧙‍♀️ Challenge: http://witchnote.{int,dom}.seccon.games:3000 Admin bot: http://witchnote.{int,dom}.seccon.games:1337

## Objective

Reproduce the documented solution for double-parser and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Usage
- Usage (command 2)

## Tools

docker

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
docker run -it --rm \
    -e SECCON_HOST=localhost \
    -e ATTACKER_BASE_URL=http://attacker.example.com \
    -p 8080:8080 --network=host \
    (docker build -q ./solver)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202411_SECCON_CTF_13_Quals/web/double-parser/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202411_SECCON_CTF_13_Quals/web/double-parser/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202503_SECCON_CTF_13_Finals/web/purexss/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202503_SECCON_CTF_13_Finals/web/twisty-xss/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202503_SECCON_CTF_13_Finals/web/witchnote/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
