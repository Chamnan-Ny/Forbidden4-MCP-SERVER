# Build

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ADF53AC68F380E1F`
> Repository: BreizhCTF/breizhctf-2025
> Original path: blockchain/blind-guy/README.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/blockchain/blind-guy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Public breizhctf 2025 write-up for Build.

## Concept

Public breizhctf 2025 write-up for Build.

## Objective

Reproduce the documented solution for Build and recover the flag.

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
docker build . -t blindguy
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run --rm --name blindguy -p 9000:80 blindguy
```

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker build . -t mysticalangel
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run --rm --name mysticalangel -p 9000:80 mysticalangel
```

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker build . -t welcomegame
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run --rm --name welcomegame -p 9000:80 welcomegame
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `blockchain/blind-guy/README.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/blockchain/blind-guy/README.md
- Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/blockchain/mystical-angel/README.md
- Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/blockchain/welcome-game/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
