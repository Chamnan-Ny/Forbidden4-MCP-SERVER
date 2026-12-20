# free-agentic-tool -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3E72A48852B6931C`
> Repository: secopssite/BHMEA26
> Original path: reversing/free-agentic-tool.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/reversing/free-agentic-tool.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** medium

## Description

A Go 1.20.5 PE that is a small C2 implant. An embedded AES-CBC key opens a debug archive that leaks the username + hostname; those deterministically derive the X25519 private key (X25519(username + '_' + hostname)), which decrypts the captured C2 session. A capture-specific final stream (T7_STREAM) yields the flag.

## Concept

A Go 1.20.5 PE that is a small C2 implant. An embedded AES-CBC key opens a debug archive that leaks the username + hostname; those deterministically derive the X25519 private key (X25519(username + '_' + hostname)), which decrypts the captured C2 session. A capture-specific final stream (T7_STREAM) yields the flag.

## Objective

Reproduce the documented solution for free-agentic-tool -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: sudo apt install -y python3 python3-pip golang-go && pip3 install pycryptodome; go install github.com/goretk/redress@latest

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag

## Tools

python, strings, file, ghidra, pycryptodome

## Phases

### flag_recovery: Flag

(Static flag.)

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `secopssite/BHMEA26`
- Path: `reversing/free-agentic-tool.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/reversing/free-agentic-tool.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
