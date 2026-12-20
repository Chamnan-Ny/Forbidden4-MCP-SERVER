# x-note

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C432F521CF5AD13C`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202112_SECCON_CTF_2021/web/x-note/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202112_SECCON_CTF_2021/web/x-note/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

Here is a secure note app! http://x-note-x.quals.seccon.jp:3000 Flag format: <REDACTED_FLAG>

## Concept

Here is a secure note app! http://x-note-x.quals.seccon.jp:3000 Flag format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for x-note and recover the flag.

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
docker compose up
```

### analysis: Usage (command 2)

Launch a challenge server: Run the author's solver: where http://attacker.example.com is an origin forwarded to http://localhost:8080.

```bash
docker run -it \
    -e SECCON_URL=http://localhost:3000 \
    -e ATTACK_URL=http://attacker.example.com \
    -p 8080:8080 --network=host \
    (docker build -q ./solver)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202112_SECCON_CTF_2021/web/x-note/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202112_SECCON_CTF_2021/web/x-note/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
