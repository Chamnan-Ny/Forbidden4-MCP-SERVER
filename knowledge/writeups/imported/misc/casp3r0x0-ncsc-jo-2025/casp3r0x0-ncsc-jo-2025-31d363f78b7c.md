# deploy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15D2AEF394E30859`
> Repository: casp3r0x0/NCSC-JO-2025
> Original path: passit [Pwn]/deploy.md
> Source: https://github.com/casp3r0x0/NCSC-JO-2025/blob/8db575a3fcc0490d746b4215679860b1495b2d5e/passit%20[Pwn]/deploy.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** NCSC JO 2025
**Difficulty:** 

## Description

to build to run the challange, note do not change the second port

## Concept

to build to run the challange, note do not change the second port

## Objective

Reproduce the documented solution for deploy and recover the flag.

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
docker build -t passit .
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run -d --rm --name passit -p 8000:8000 passit
```

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker build -t pwn360 .
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run -d --rm --name pwn360 -p 8000:8000 pwn360
```

## Source

- Repository: `casp3r0x0/NCSC-JO-2025`
- Path: `passit [Pwn]/deploy.md`
- Commit: `8db575a3fcc0490d746b4215679860b1495b2d5e`
- URL: https://github.com/casp3r0x0/NCSC-JO-2025/blob/8db575a3fcc0490d746b4215679860b1495b2d5e/passit%20[Pwn]/deploy.md
- Source: https://github.com/casp3r0x0/NCSC-JO-2025/blob/8db575a3fcc0490d746b4215679860b1495b2d5e/pwn360%20[Pwn]/deploy.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
