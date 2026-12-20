# PWN#005 — "Document Store" (:) — 150 pts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7438651118A86C36`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: pwn/pwn005.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn005.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `ret2libc`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompts : Address: puis Length: . Parsing entier = strtol(.., 0) : accepte 0x.., octal 0.., décimal. abc/0b.. → 0. Length validé : doit être 1..1024 (0 ou ≥ un max → Invalid length.; 4096 refusé, 1024 OK). Comportement : équivaut à write(1, addr, len). Adresse non mappée → 0 octet (pas de crash → copie sûre type write() qui EFAULT). Donc lecture arbitraire vraie, mais il faut une adresse valide. Aucune adresse fixe lisible trouvée (sérialisé) : ni non-PIE 0x400000+, ni défauts ASLR-off 0x5555..., 0x7ffff7.... ⇒ PIE + ASLR actif.

## Concept

Prompts : Address: puis Length: . Parsing entier = strtol(.., 0) : accepte 0x.., octal 0.., décimal. abc/0b.. → 0. Length validé : doit être 1..1024 (0 ou ≥ un max → Invalid length.; 4096 refusé, 1024 OK). Comportement : équivaut à write(1, addr, len). Adresse non mappée → 0 octet (pas de crash → copie sûre type write() qui EFAULT). Donc lecture arbitraire vraie, mais il faut une adresse valide. Aucune adresse fixe lisible trouvée (sérialisé) : ni non-PIE 0x400000+, ni défauts ASLR-off 0x5555..., 0x7ffff7.... ⇒ PIE + ASLR actif.

## Objective

Reproduce the documented solution for PWN#005 — "Document Store" (:) — 150 pts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Service observé

## Phases

### analysis: Service observé

Menu en boucle sur une connexion :

Documented artifact:
=== Document Store ===
1) Peek memory  2) Checkout
>

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `pwn/pwn005.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn005.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
