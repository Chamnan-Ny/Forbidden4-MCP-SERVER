# Build and deployment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-70D7530099901E01`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: rev/whatwho/build/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/whatwho/build/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

From this directory: The player files are written to:

## Concept

From this directory: The player files are written to:

## Objective

Reproduce the documented solution for Build and deployment and recover the flag.

## Prerequisites

- Install: sudo apt-get install -y build-essential python3 file

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Native Ubuntu x86-64 build
- Docker deployment
- Docker deployment (command 2)
- Cross-build the handout

## Tools

netcat, python, file, docker

## Phases

### analysis: Native Ubuntu x86-64 build

From this directory: The player files are written to:

```bash
sudo apt-get update
sudo apt-get install -y build-essential python3 file

make clean
make release
```

**Expected:** ../dist/whatwho
../dist/vault.wwc

### analysis: Docker deployment

Connect to the deployed challenge: The service runs as an unprivileged account, obtains a fresh 64-bit seed for each connection, and reads the flag only from WHATWHO_FLAG.

```bash
export WHATWHO_FLAG='<REDACTED_FLAG>'
export WHATWHO_PORT=28451
docker compose up -d --build
```

### analysis: Docker deployment (command 2)

Connect to the deployed challenge: The service runs as an unprivileged account, obtains a fresh 64-bit seed for each connection, and reads the flag only from WHATWHO_FLAG.

```bash
nc 127.0.0.1 28451
```

### analysis: Cross-build the handout

On a non-Linux organizer machine with Docker Buildx: This produces the same Linux amd64 player files in ../dist.

```bash
make dist
```

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `rev/whatwho/build/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/rev/whatwho/build/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
