# Daytona

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-320B01ABA80BA4A7`
> Repository: SunshineCTF/SunshineCTF-2025-Public
> Original path: i95/Daytona/README.md
> Source: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/i95/Daytona/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** SunshineCTF 2025 Public
**Difficulty:** 

## Description

Public sunshinectf 2025 public write-up for Daytona.

## Concept

Public sunshinectf 2025 public write-up for Daytona.

## Objective

Reproduce the documented solution for Daytona and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Debugging
- Debugging (command 2)

## Tools

gdb, docker

## Phases

### analysis: Debugging

In another terminal:

```bash
qemu-aarch64-static -g 1234 ./daytona
```

### analysis: Debugging (command 2)

In another terminal:

```bash
sudo apt install -y gdb-multiarch

gdb-multiarch ./daytona

gdb> target remote :1234
```

## Source

- Repository: `SunshineCTF/SunshineCTF-2025-Public`
- Path: `i95/Daytona/README.md`
- Commit: `2298771a7313a38d5bfbdca94f558b75b9eaf1ac`
- URL: https://github.com/SunshineCTF/SunshineCTF-2025-Public/blob/2298771a7313a38d5bfbdca94f558b75b9eaf1ac/i95/Daytona/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
