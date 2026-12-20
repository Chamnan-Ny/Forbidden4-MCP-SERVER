# PWN#004 — Pets Shelter (FSOP House of Apple 2 + freelist poisoning)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C13D001BEE2FA2F9`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: pwn/pwn004-pets.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn004-pets.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

Service de gestion d'animaux de compagnie en C++. Le binaire est un ELF x86-64 strippe (pas de symboles). Aucune libc n'est fournie ; le service distant utilise la glibc 2.43-5, identifiee par empreinte de symboles (fingerprinting des offsets GOT). Le binaire contient le meme allocateur de pool que PWN#003, mais avec une rotation de 7 (au lieu de 13) pour l'encodage mangle :

## Concept

Service de gestion d'animaux de compagnie en C++. Le binaire est un ELF x86-64 strippe (pas de symboles). Aucune libc n'est fournie ; le service distant utilise la glibc 2.43-5, identifiee par empreinte de symboles (fingerprinting des offsets GOT). Le binaire contient le meme allocateur de pool que PWN#003, mais avec une rotation de 7 (au lieu de 13) pour l'encodage mangle :

## Objective

Reproduce the documented solution for PWN#004 — Pets Shelter (FSOP House of Apple 2 + freelist poisoning) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Contexte
- Etape 1 — Fuite libc
- Resultat

## Tools

file

## Phases

### analysis: Contexte

Service de gestion d'animaux de compagnie en C++. Le binaire est un ELF x86-64 strippe (pas de symboles). Aucune libc n'est fournie ; le service distant utilise la glibc 2.43-5, identifiee par empreinte de symboles (fingerprinting des offsets GOT). Le binaire contient le meme allocateur de pool que PWN#003, mais avec une rotation de 7 (au lieu de 13) pour l'encodage mangle :

Documented artifact:
mangle(ptr, node) = ptr XOR rol(node, 7)

### analysis: Etape 1 — Fuite libc

Par empoisonnement de la freelist (meme principe que PWN#003, avec rol 7 au lieu de rol 13), detourner une allocation vers les metadonnees d'un objet et remplacer son callback par puts@PLT pointant vers puts@GOT.

Documented artifact:
libc_base = puts_leak - puts_offset_glibc_2.43

### analysis: Resultat

Shell obtenu via FSOP. Le flag a ete lu depuis la variable d'environnement FLAG= et depuis /flag/flag.txt.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `pwn/pwn004-pets.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn004-pets.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
