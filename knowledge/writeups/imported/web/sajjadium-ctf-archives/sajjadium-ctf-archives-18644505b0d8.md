# Wild DevTools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F804A06DFBE046CE`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/BSidesTLV/2022/web/WildDevTools/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/BSidesTLV/2022/web/WildDevTools/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

1. Install Docker 2. Add DEV=1 environment variable to the screenshoter service in docker-compose.yaml file. 3. Run docker-compose up 4. Once setup is complete, you may access the app at http://localhost

## Concept

1. Install Docker 2. Add DEV=1 environment variable to the screenshoter service in docker-compose.yaml file. 3. Run docker-compose up 4. Once setup is complete, you may access the app at http://localhost

## Objective

Reproduce the documented solution for Wild DevTools and recover the flag.

## Prerequisites

- 1. Install Docker 2. Add DEV=1 environment variable to the screenshoter service in docker-compose.yaml file. 3. Run docker-compose up 4. Once setup is complete, you may access the app at http://localhost

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Proof of work
- Proof of work (command 2)

## Tools

file, docker

## Phases

### analysis: Proof of work

This have nothing to do with the challenge, we only use this as a rate limiting mechanism. Please work locally untill you are confident you have a working solution. Before making a request to the /screenshot in production you would have to solve a proof of work puzzle. To get the puzzle make a GET request to /screenshot and extract the following response headers. 1. X-PUZZLE - 32 random bytes 2. X-PUZZLE-EXPIRATION - puzzle expiration in seconds 3. X-DIFFICULTY - the minimum number of leading ze

```bash
$: go run pow.go
```

**Expected:** output of pow.

### analysis: Proof of work (command 2)

This have nothing to do with the challenge, we only use this as a rate limiting mechanism. Please work locally untill you are confident you have a working solution. Before making a request to the /screenshot in production you would have to solve a proof of work puzzle. To get the puzzle make a GET request to /screenshot and extract the following response headers. 1. X-PUZZLE - 32 random bytes 2. X-PUZZLE-EXPIRATION - puzzle expiration in seconds 3. X-DIFFICULTY - the minimum number of leading ze

```bash
cd /pow
docker build . -t pow
docker run pow
```

**Expected:** output of pow.

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/BSidesTLV/2022/web/WildDevTools/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/BSidesTLV/2022/web/WildDevTools/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
