# ASLR must be enabled

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8045CE9EED058AEE`
> Repository: casp3r0x0/NCSC-JO-2025
> Original path: pwn202 [Pwn]/pwn202/deploy.md
> Source: https://github.com/casp3r0x0/NCSC-JO-2025/blob/8db575a3fcc0490d746b4215679860b1495b2d5e/pwn202%20[Pwn]/pwn202/deploy.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** NCSC JO 2025
**Difficulty:** 

## Description

Public ncsc jo 2025 write-up for enable ASLR on the Host.

## Concept

Public ncsc jo 2025 write-up for enable ASLR on the Host.

## Objective

Reproduce the documented solution for enable ASLR on the Host and recover the flag.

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
docker build -t pwn202 .
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run -d --rm --name pwn202 -p 8000:8000 pwn202
```

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker build -t pwner .
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run -d --rm --name pwner -p 8000:8000 pwner
```

## Source

- Repository: `casp3r0x0/NCSC-JO-2025`
- Path: `pwn202 [Pwn]/pwn202/deploy.md`
- Commit: `8db575a3fcc0490d746b4215679860b1495b2d5e`
- URL: https://github.com/casp3r0x0/NCSC-JO-2025/blob/8db575a3fcc0490d746b4215679860b1495b2d5e/pwn202%20[Pwn]/pwn202/deploy.md
- Source: https://github.com/casp3r0x0/NCSC-JO-2025/blob/8db575a3fcc0490d746b4215679860b1495b2d5e/pwner%20[Pwn]/deploy.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
