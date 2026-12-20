# Cookie Spinner

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB8D9CDADDA0B04D`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202112_SECCON_CTF_2021/web/cookie-spinner/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202112_SECCON_CTF_2021/web/cookie-spinner/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

Do you like cookies? If so, go here now!

## Concept

Do you like cookies? If so, go here now!

## Objective

Reproduce the documented solution for Cookie Spinner and recover the flag.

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
    -e HOOK_URL=http://attacker.example.com \
    -p 8080:8080 --network=host \
    (docker build -q ./solver)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202112_SECCON_CTF_2021/web/cookie-spinner/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202112_SECCON_CTF_2021/web/cookie-spinner/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
