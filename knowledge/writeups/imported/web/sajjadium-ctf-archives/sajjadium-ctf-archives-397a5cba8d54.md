# FoodAPI

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A386D080EFFC0A3C`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/Hack.lu/2022/web/foodAPI/src/readme.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Hack.lu/2022/web/foodAPI/src/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Note: bot-master is not supposed to be vuln it is just used to queue the requests to the challenge-image Note: only .env-challenge and bot-master-config.json have been changed to hide secrets

## Concept

Note: bot-master is not supposed to be vuln it is just used to queue the requests to the challenge-image Note: only .env-challenge and bot-master-config.json have been changed to hide secrets

## Objective

Reproduce the documented solution for FoodAPI and recover the flag.

## Prerequisites

- Note: bot-master is not supposed to be vuln it is just used to queue the requests to the challenge-image Note: only .env-challenge and bot-master-config.json have been changed to hide secrets

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Run the whole Setup

## Tools

docker

## Phases

### analysis: Run the whole Setup

Note: bot-master is not supposed to be vuln it is just used to queue the requests to the challenge-image Note: only .env-challenge and bot-master-config.json have been changed to hide secrets

```bash
cd browser-bot/challenge-image
docker build -t challenge_image .
cd ..
docker-compose up
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/Hack.lu/2022/web/foodAPI/src/readme.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Hack.lu/2022/web/foodAPI/src/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
