# Building/Running image locally

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A862350BB5312FF`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/justCTF/2022/web/BabyXSLeak/bot/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/justCTF/2022/web/BabyXSLeak/bot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Just bot (google-chrome-stable), no bugs here. You don't need to review this folder.

## Concept

Just bot (google-chrome-stable), no bugs here. You don't need to review this folder.

## Objective

Reproduce the documented solution for Building/Running image locally and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
nix build .#defaultPackage.x86_64-linux
docker load < ./result
docker run --rm -it bot -url http://httpbin.org/ip

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker build -t bot -f flake.nix .
docker run --rm -it bot -url http://httpbin.org/ip
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** nix build .#packages.x86_64-linux.app
./result/bin/bot -h

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/justCTF/2022/web/BabyXSLeak/bot/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/justCTF/2022/web/BabyXSLeak/bot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
