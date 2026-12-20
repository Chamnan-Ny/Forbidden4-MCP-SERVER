# Sequence as a Service 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-646ED9E784664E5C`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202112_SECCON_CTF_2021/web/sequence-as-a-service-1/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202112_SECCON_CTF_2021/web/sequence-as-a-service-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

I've heard that SaaS is very popular these days. So, I developed it, too. You can access it here. Note: It is possible to solve SaaS 2 even if you don't solve SaaS 1.

## Concept

I've heard that SaaS is very popular these days. So, I developed it, too. You can access it here. Note: It is possible to solve SaaS 2 even if you don't solve SaaS 1.

## Objective

Reproduce the documented solution for Sequence as a Service 1 and recover the flag.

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
docker compose up
```

### analysis: Usage (command 2)

Launch a challenge server: Run the author's solver:

```bash
docker run -it \
    -e SECCON_URL=http://localhost:3000 \
    --network=host \
    (docker build -q ./solver)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202112_SECCON_CTF_2021/web/sequence-as-a-service-1/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202112_SECCON_CTF_2021/web/sequence-as-a-service-1/README.md
- Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202112_SECCON_CTF_2021/web/sequence-as-a-service-2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
