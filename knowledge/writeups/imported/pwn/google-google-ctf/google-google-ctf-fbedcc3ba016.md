# v8box

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-740214FCBACDC95A`
> Repository: google/google-ctf
> Original path: 2023/quals/sandbox-v8box/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/sandbox-v8box/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** 2023
**Difficulty:** 

## Description

This might take some time because it needs to rebuild V8. If you do this, you will also need to update the exploit because it will break. Specifically, the offsets of the ROP gadgets and function pointer leak need to be updated. The constants are all at the top of the exploit (healthcheck/pwn.js).

## Concept

This might take some time because it needs to rebuild V8. If you do this, you will also need to update the exploit because it will break. Specifically, the offsets of the ROP gadgets and function pointer leak need to be updated. The constants are all at the top of the exploit (healthcheck/pwn.js).

## Objective

Reproduce the documented solution for v8box and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to rebuild the challenge

## Phases

### analysis: How to rebuild the challenge

This might take some time because it needs to rebuild V8. If you do this, you will also need to update the exploit because it will break. Specifically, the offsets of the ROP gadgets and function pointer leak need to be updated. The constants are all at the top of the exploit (healthcheck/pwn.js).

```bash
cd challenge
make
```

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/sandbox-v8box/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/sandbox-v8box/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
