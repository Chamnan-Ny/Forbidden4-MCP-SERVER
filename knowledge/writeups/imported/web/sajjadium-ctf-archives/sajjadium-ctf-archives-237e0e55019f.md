# Note API

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4EFFCCC84D34D7E3`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/CCCamp/2023/web/Awesome_Notepad/note-pad-api/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/CCCamp/2023/web/Awesome_Notepad/note-pad-api/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

This is the backend API for The Note taking applicationthe note taking application. Implemented features are Save notes in database update notes in database Delete notes from the database

## Concept

This is the backend API for The Note taking applicationthe note taking application. Implemented features are Save notes in database update notes in database Delete notes from the database

## Objective

Reproduce the documented solution for Note API and recover the flag.

## Prerequisites

- List of major libraries and tools: Apollo GraphQL node-json-db

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to use
- Run
- Docker
- Docker (command 2)

## Tools

docker

## Phases

### analysis: How to use

Install it and run in dev mode:

```bash
yarn
yarn dev
```

### analysis: Run

To start the application:

```bash
yarn start
```

### analysis: Docker

Build a docker image from the _Dockerfile_ included. To start both the app and the needed api. First make sure you have built both docker images. Instruction on how to build the docker for the App The following command can be used to create a docker image of the api:

```bash
yarn docker:build
```

### analysis: Docker (command 2)

Build a docker image from the _Dockerfile_ included. To start both the app and the needed api. First make sure you have built both docker images. Instruction on how to build the docker for the App The following command can be used to create a docker image of the api:

```bash
docker-compose up
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/CCCamp/2023/web/Awesome_Notepad/note-pad-api/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/CCCamp/2023/web/Awesome_Notepad/note-pad-api/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
