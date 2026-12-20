# Secret Pwnhub Academy Rewards Club

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B69DBE3B1E206762`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/Hack.lu/2020/secret-pwnhub-academy-rewards-club-1/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Hack.lu/2020/secret-pwnhub-academy-rewards-club-1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

To connect to the original challenge, simply connect like the following:

## Concept

To connect to the original challenge, simply connect like the following:

## Objective

Reproduce the documented solution for Secret Pwnhub Academy Rewards Club and recover the flag.

## Prerequisites

- To connect to the original challenge, simply connect like the following: To debug the target, you can use ./run_docker_gdbserver.sh similarly

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge Setup
- Debug Setup

## Tools

netcat, gdb, docker

## Phases

### analysis: Challenge Setup

To connect to the original challenge, simply connect like the following:

Documented artifact:
# 1. Start docker
./start_docker.sh
# 2. Connect to Service
nc localhost 4444

### analysis: Debug Setup

To debug the target, you can use ./run_docker_gdbserver.sh similarly

Documented artifact:
# 1. Start docker, exposing gdb server and waiting for connection.
./run_docker_gdbserver.sh
# 2. Connect to service from another shell and you will get gdb on the first one
nc localhost 4444

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/Hack.lu/2020/secret-pwnhub-academy-rewards-club-1/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/Hack.lu/2020/secret-pwnhub-academy-rewards-club-1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
