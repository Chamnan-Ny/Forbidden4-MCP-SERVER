# Build the Docker image

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A25FC683981CD0F`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/corCTF/2025/rev/yourock/INSTRUCTIONS.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/corCTF/2025/rev/yourock/INSTRUCTIONS.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Ctfs
**Difficulty:** 

## Description

First time creation takes ~5 minutes due to Cuttlefish initialization. Subsequent boots are much faster.

## Concept

First time creation takes ~5 minutes due to Cuttlefish initialization. Subsequent boots are much faster.

## Objective

Reproduce the documented solution for Build the Docker image and recover the flag.

## Prerequisites

- First time creation takes ~5 minutes due to Cuttlefish initialization. Subsequent boots are much faster.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, gdb, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./build-docker-image.sh
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
./corphone create
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./corphone stop
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
./corphone start
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
./corphone delete
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
./corphone delete
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/corCTF/2025/rev/yourock/INSTRUCTIONS.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/corCTF/2025/rev/yourock/INSTRUCTIONS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
