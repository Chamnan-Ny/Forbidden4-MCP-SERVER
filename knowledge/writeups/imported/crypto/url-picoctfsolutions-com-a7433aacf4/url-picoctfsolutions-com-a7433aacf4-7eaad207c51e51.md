# gogo picoCTF 2021 Solution - picoctf 2021 gogo

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10310EE503AC80EC`
> Repository: url/picoctfsolutions-com-a7433aacf4
> Original path: https://picoctfsolutions.com/picoctf-2021-gogo
> Source: https://picoctfsolutions.com/picoctf-2021-gogo
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A weird binary compiled from Go. It asks for a password and then for an 'unhashed key'. The Go runtime makes the disassembly large, but the check reduces to recovering one 32-character password by XOR and one short key by cracking an MD5 hash.

## Concept

A weird binary compiled from Go. It asks for a password and then for an 'unhashed key'. The Go runtime makes the disassembly large, but the check reduces to recovering one 32-character password by XOR and one short key by cracking an MD5 hash.

## Objective

Apply the documented picoctf 2021 gogo technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A weird binary compiled from Go. It asks for a password and then for an 'unhashed key'. The Go runtime makes the disassembly large, but the check reduces to recovering one 32-chara
- picoctf 2021 gogo

## Tools

netcat

## Phases

### analysis: Recognize picoctf 2021 gogo

A weird binary compiled from Go. It asks for a password and then for an 'unhashed key'. The Go runtime makes the disassembly large, but the check reduces to recovering one 32-character password by XOR and one short key by cracking an MD5 hash.

### exploitation: picoctf 2021 gogo

Apply the documented picoctf 2021 gogo technique with challenge-specific parameters and inspect the result.

```bash
nc
 mercury.picoctf.net
```

## Source

- Repository: `url/picoctfsolutions-com-a7433aacf4`
- Path: `https://picoctfsolutions.com/picoctf-2021-gogo`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-gogo

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
