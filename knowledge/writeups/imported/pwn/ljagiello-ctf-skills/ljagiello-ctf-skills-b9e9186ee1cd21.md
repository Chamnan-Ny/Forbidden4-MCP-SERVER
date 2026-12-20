# Bash — pwnable.tw (200 pts) - Challenge Overview

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5EDCD83CFDF4718`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/pwnable-tw/bash.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bash.md#challenge-overview
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A restricted-environment challenge. The player is dropped into an interactive bash 4.3.0 shell running as the low-privilege bash user. The flag at /flag is root-owned (chmod 400), but a root-owned xinetd service on 127.0.0.1:1337 will cat /flag when connected. The goal is to make a TCP connection to localhost:1337 from within the restricted shell.

## Concept

A restricted-environment challenge. The player is dropped into an interactive bash 4.3.0 shell running as the low-privilege bash user. The flag at /flag is root-owned (chmod 400), but a root-owned xinetd service on 127.0.0.1:1337 will cat /flag when connected. The goal is to make a TCP connection to localhost:1337 from within the restricted shell.

## Objective

Apply the documented Challenge Overview technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A restricted-environment challenge. The player is dropped into an interactive bash 4.3.0 shell running as the low-privilege bash user. The flag at /flag is root-owned (chmod 400),
- Challenge Overview

## Tools

python

## Phases

### analysis: Recognize Challenge Overview

A restricted-environment challenge. The player is dropped into an interactive bash 4.3.0 shell running as the low-privilege bash user. The flag at /flag is root-owned (chmod 400), but a root-owned xinetd service on 127.0.0.1:1337 will cat /flag when connected. The goal is to make a TCP connection to localhost:1337 from within the restricted shell.

### exploitation: Challenge Overview

Apply the documented challenge overview technique with challenge-specific parameters and inspect the result.

```python
Deployment (from Dockerfile):
  Base:       ubuntu:16.04
  Shell:      bash 4.3.0 (custom binary, --noprofile --norc -i)
  User:       bash (low privilege)
  Binaries:   chmod o-x /bin/* /sbin/* /usr/bin/* /usr/sbin/*
              chmod o+x /bin/cat /bin/ls           # only cat and ls are executable
  Filesystem: /tmp, /var/tmp, /dev/shm, /home/bash all read-only bind-mounted
  Flag:       root:root 400 /flag
  Flag svc:   xinetd on 127.0.0.1:1337 — runs "cat /flag" as root
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/pwnable-tw/bash.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bash.md#challenge-overview
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/pwnable-tw/bash.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
