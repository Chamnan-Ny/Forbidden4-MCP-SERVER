# getout1 warmup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AE898CD9DC6A49D1`
> Repository: BSidesSF/ctf-2023-release
> Original path: getout1-warmup/README.md
> Source: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/getout1-warmup/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2023 Release
**Difficulty:** 

## Description

Quick notes... To compile: cd challenge / make - it will use docker (though I've been testing with podman) To run a specific level in debug mode, provide the port and services file: To run it in Docker:

## Concept

Quick notes... To compile: cd challenge / make - it will use docker (though I've been testing with podman) To run a specific level in debug mode, provide the port and services file: To run it in Docker:

## Objective

Reproduce the documented solution for getout1 warmup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
make clean && CFLAGS=-DDEBUG make && LD_LIBRARY_PATH=. ./getoutrpc (random 1025 50000) ./rpcservices.test
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
make clean && docker build . -t test && docker run -p1337:1337 --rm -ti test
```

## Source

- Repository: `BSidesSF/ctf-2023-release`
- Path: `getout1-warmup/README.md`
- Commit: `d70810417443c014be4496ece97787db2d75e7ee`
- URL: https://github.com/BSidesSF/ctf-2023-release/blob/d70810417443c014be4496ece97787db2d75e7ee/getout1-warmup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
