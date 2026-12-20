# CTF Reverse - Anti-Analysis CTF Writeups - ConfuserEx Dynamic Module Dump via Constructor Breakpoint (Kaspersky 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EAB2657BE4BA8B16`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/anti-analysis-ctf.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/anti-analysis-ctf.md#confuserex-dynamic-module-dump-via-constructor-breakpoint-kaspersky-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

ConfuserEx (.NET protector) encrypts method bodies and decrypts them at runtime from a constructor. Break on the constructor in dnSpy, step until the dynamic module is fully built in memory, right-click → Save Module to dump the decrypted assembly with tokens intact. Run de4dot over the dump to rename obfuscated symbols.

## Concept

Apply the documented ConfuserEx Dynamic Module Dump via Constructor Breakpoint (Kaspersky 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented ConfuserEx Dynamic Module Dump via Constructor Breakpoint (Kaspersky 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- ConfuserEx (.NET protector) encrypts method bodies and decrypts them at runtime from a constructor. Break on the constructor in dnSpy, step until the dynamic module is fully built
- ConfuserEx Dynamic Module Dump via Constructor Breakpoint (Kaspersky 2018)

## Tools

file

## Phases

### analysis: Recognize ConfuserEx Dynamic Module Dump via Constructor Breakpoint (Kaspersky 2018)

ConfuserEx (.NET protector) encrypts method bodies and decrypts them at runtime from a constructor. Break on the constructor in dnSpy, step until the dynamic module is fully built in memory, right-click → Save Module to dump the decrypted assembly with tokens intact. Run de4dot over the dump to rename obfuscated symbols.

### exploitation: ConfuserEx Dynamic Module Dump via Constructor Breakpoint (Kaspersky 2018)

Apply the documented confuserex dynamic module dump via constructor breakpoint (kaspersky 2018) technique with challenge-specific parameters and inspect the result.

**Expected:** dnSpy:
  File → Open → target.exe
  Assembly Explorer →  .cctor → F9 (breakpoint)
  F5 to run; wait until loaded
  Right-click assembly → Save Module → out.exe
$ de4dot out.exe        # symbol cleanup

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/anti-analysis-ctf.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/anti-analysis-ctf.md#confuserex-dynamic-module-dump-via-constructor-breakpoint-kaspersky-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
