# another onion

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9AD965EB18778D96`
> Repository: dicegang/dicectf-quals-2026-challenges
> Original path: rev/another-onion/README.md
> Source: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/another-onion/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Dicectf Quals 2026 Challenges
**Difficulty:** 

## Description

The only distributable file is dist.zip.

## Concept

The only distributable file is dist.zip.

## Objective

Reproduce the documented solution for another onion and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Instanced Container
- End-to-End Compose Test

## Tools

file, docker

## Phases

### analysis: Instanced Container

This repo now includes a containerized service for per-instance deployment: On container startup, instance_server.py generates a random token. That token is used as the runtime "flag input" for generate.py + compile.sh, producing packed_instance. HTTP serves the packed binary at GET /binary. A plain TCP service accepts one line (the recovered token). If correct, it returns the real flag. Build and run: Default ports: HTTP: 8000 Token submit TCP: 31337

```bash
docker build -t another-onion .
docker run --rm -p 8000:8000 -p 31337:31337 -e FLAG='<REDACTED_FLAG>' another-onion
```

**Expected:** returns the real flag.

### analysis: End-to-End Compose Test

docker-compose-test.yaml launches: challenge: the instance-generating challenge container. solver: downloads the packed binary from challenge HTTP, runs the solver, executes the solved binary to recover the token, submits it over TCP, and prints the returned flag. NSEGMENTS is shared across both services:

```bash
NSEGMENTS=512 FLAG='<REDACTED_FLAG>' docker compose -f docker-compose-test.yaml up --build --abort-on-container-exit --exit-code-from solver
```

**Expected:** returned flag.

## Source

- Repository: `dicegang/dicectf-quals-2026-challenges`
- Path: `rev/another-onion/README.md`
- Commit: `308891d205d5d16329b0c0e888f430f73b35d54b`
- URL: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/rev/another-onion/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
