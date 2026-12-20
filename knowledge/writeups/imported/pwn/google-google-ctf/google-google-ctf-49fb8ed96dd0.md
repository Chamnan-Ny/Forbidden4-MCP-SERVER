# EBPF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4D9C24769952844A`
> Repository: google/google-ctf
> Original path: 2021/quals/pwn-ebpf/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/pwn-ebpf/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

Note, that healthcheck has the Makefile as it needs to compile the exploit first.

## Concept

Note, that healthcheck has the Makefile as it needs to compile the exploit first.

## Objective

Reproduce the documented solution for EBPF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build and Deploy
- Healthcheck

## Phases

### analysis: Build and Deploy

Perform the documented Build and Deploy step.

```bash
cd pwn-ebpf
make -C challenge && kctf chal start
```

### analysis: Healthcheck

Note, that healthcheck has the Makefile as it needs to compile the exploit first.

```bash
make -C healthcheck
```

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/pwn-ebpf/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/pwn-ebpf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
