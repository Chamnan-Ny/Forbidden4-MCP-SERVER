# Deployment Guide

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2EAF6F986287FEBD`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: Web/WebForge/README.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Web/WebForge/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

1. Make sure Docker and Docker Compose are installed on your system & make sure the container runtime process is running. 2. Clone the repository and cd into it: 4. Once started, the challenge will be available at:

## Concept

1. Make sure Docker and Docker Compose are installed on your system & make sure the container runtime process is running. 2. Clone the repository and cd into it: 4. Once started, the challenge will be available at:

## Objective

Reproduce the documented solution for Deployment Guide and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Building and Running the Challenge
- Building and Running the Challenge (command 2)
- Building and Running the Challenge (command 3)
- Stopping the Challenge

## Tools

git, docker

## Phases

### analysis: Building and Running the Challenge

1. Make sure Docker and Docker Compose are installed on your system & make sure the container runtime process is running. 2. Clone the repository and cd into it: 4. Once started, the challenge will be available at:

```bash
git clone https://github.com/SunshineCTF/2025-Web-Forge.git
cd 2025-Web-Forge
```

### analysis: Building and Running the Challenge (command 2)

1. Make sure Docker and Docker Compose are installed on your system & make sure the container runtime process is running. 2. Clone the repository and cd into it: 4. Once started, the challenge will be available at:

```bash
chmod +x build_challenge.sh
./build_challenge.sh
```

### analysis: Building and Running the Challenge (command 3)

1. Make sure Docker and Docker Compose are installed on your system & make sure the container runtime process is running. 2. Clone the repository and cd into it: 4. Once started, the challenge will be available at:

```cpp
http://:3000/
```

### analysis: Stopping the Challenge

To stop and remove running containers (without deleting volumes):

```bash
docker compose down
```

### analysis: Maintenance Notes

In order to monitor activity or debug:

```bash
docker compose logs -f forge
```

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `Web/WebForge/README.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/Web/WebForge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
