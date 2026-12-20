# Deployment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5785C8F6F4A23E67`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/InCTF/2021/web/json_analyser/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/InCTF/2021/web/json_analyser/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Public ctfs write-up for Deployment.

## Concept

Reproduce the documented solution for Deployment and recover the flag.

## Objective

Reproduce the documented solution for Deployment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker build -t waf .
docker run -d -p 5555:5555 waf
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker build -t app .
docker run -d -p 8088:8088 app
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/InCTF/2021/web/json_analyser/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/InCTF/2021/web/json_analyser/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
