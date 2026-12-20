# cosmofile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6FE86DD8B8687F64`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: pwn/cosmofile/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/pwn/cosmofile/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

Have you ever read files? Hopefully, this will teach you how to read them. Go read the code, the Dockerfile, the fake flag, and the secrets of the universe... and the real flag, of course. Before you complain to the admins, test your exploit locally. To set up a local challenge environment, you can run the following command, on the same directory as the provided Dockerfile: For those that have podman or rootless installations of Docker, you will need to build and run the container as root. Any issues you find are most likely intended and are part of the challenge, except for availability issues.

## Concept

Have you ever read files? Hopefully, this will teach you how to read them. Go read the code, the Dockerfile, the fake flag, and the secrets of the universe... and the real flag, of course. Before you complain to the admins, test your exploit locally. To set up a local challenge environment, you can run the following command, on the same directory as the provided Dockerfile: For those that have podman or rootless installations of Docker, you will need to build and run the container as root. Any issues you find are most likely intended and are part of the challenge, except for availability issues.

## Objective

Reproduce the documented solution for cosmofile and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Building/Deployment

## Tools

docker

## Phases

### analysis: Building/Deployment

Follow the typical redpwn jail workflow.

```bash
docker run -p 5000:5000 --privileged $(docker build -q .)
```

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `pwn/cosmofile/README.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/pwn/cosmofile/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
