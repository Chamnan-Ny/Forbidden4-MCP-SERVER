# piyosay

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05DE4D164EF9A8B2`
> Repository: jesusgavancho/my-ctf-challenges
> Original path: challenges/202211_SECCON_CTF_2022_Quals/web/piyosay/README.md
> Source: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202211_SECCON_CTF_2022_Quals/web/piyosay/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

I know the combination of DOMPurify and Trusted Types is a perfect defense for XSS attacks. http://piyosay.seccon.games:3000

## Concept

I know the combination of DOMPurify and Trusted Types is a perfect defense for XSS attacks. http://piyosay.seccon.games:3000

## Objective

Reproduce the documented solution for piyosay and recover the flag.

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
docker run -it \
    -e SECCON_BASE_URL=http://localhost:3000 \
    -e ATTACK_BASE_URL=http://attacker.example.com \
    -p 8080:8080 --network=host \
    (docker build -q ./solver)
```

## Source

- Repository: `jesusgavancho/my-ctf-challenges`
- Path: `challenges/202211_SECCON_CTF_2022_Quals/web/piyosay/README.md`
- Commit: `325bbde6aaf1b2b2d07f3ddedf734094af81ec94`
- URL: https://github.com/jesusgavancho/my-ctf-challenges/blob/325bbde6aaf1b2b2d07f3ddedf734094af81ec94/challenges/202211_SECCON_CTF_2022_Quals/web/piyosay/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
