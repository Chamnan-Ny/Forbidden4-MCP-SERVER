# The Salt Crown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36769EA57F9986DA`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: gamepwn/The Salt Crown/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/gamepwn/The%20Salt%20Crown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** hard

## Description

Run the game. Cross the six rooms to the Registry Altar and fight Cassian. Deal one full 5000-HP cycle. His HP hits zero and — instead of dying — the game shows DEATH DISPUTED, consumes one of his memories, and restores him to full. You can repeat this forever; normal combat never drops the flag. Throwing the two files at Detect It Easy is unremarkable — both look like plain MSVC binaries and the DLL's packer is *not* detected: But a closer look at the DLL's section table gives it away: sections named .slt0 / .slt1 / .slt2 (with .slt1 at ~7.9 entropy = compressed) and a SCN! marker where UPX! normally lives. This is a UPX fork with the identifiers renamed so stock UPX and signature scanners

## Concept

Run the game. Cross the six rooms to the Registry Altar and fight Cassian. Deal one full 5000-HP cycle. His HP hits zero and — instead of dying — the game shows DEATH DISPUTED, consumes one of his memories, and restores him to full. You can repeat this forever; normal combat never drops the flag. Throwing the two files at Detect It Easy is unremarkable — both look like plain MSVC binaries and the DLL's packer is *not* detected: But a closer look at the DLL's section table gives it away: sections named .slt0 / .slt1 / .slt2 (with .slt1 at ~7.9 entropy = compressed) and a SCN! marker where UPX! normally lives. This is a UPX fork with the identifiers renamed so stock UPX and signature scanners

## Objective

Reproduce the documented solution for The Salt Crown and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 6. The flag

## Tools

file, ghidra, x64dbg

## Phases

### flag_recovery: 6. The flag

Advance the dialogue into THE CONSTRAINT RECORD. The native core reconstructs the transcript-bound key, decrypts a 1,024-block AES-256-GCM drawing program, and rasterises the flag stroke by stroke directly into the panel (test build shown — the real flag renders the same way):

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `gamepwn/The Salt Crown/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/gamepwn/The%20Salt%20Crown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
