# PWN#001 — Vault Terminal (oracle memoire + seccomp bypass)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A40C4CAB510CA890`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: pwn/pwn001.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn001.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

Premier challenge de la serie Vault Terminal. Le binaire est un ELF x86-64 non-PIE, avec Full RELRO, canary et NX actifs. L'enonce indique d'obtenir un shell sur l'hote distant et de lire le flag — mais c'est une fausse piste deliberee.

## Concept

Premier challenge de la serie Vault Terminal. Le binaire est un ELF x86-64 non-PIE, avec Full RELRO, canary et NX actifs. L'enonce indique d'obtenir un shell sur l'hote distant et de lire le flag — mais c'est une fausse piste deliberee.

## Objective

Reproduce the documented solution for PWN#001 — Vault Terminal (oracle memoire + seccomp bypass) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Chaine ROP (deux etapes)
- Resultat

## Phases

### analysis: Chaine ROP (deux etapes)

Etape 1 — Fuite libc : Resultat : l'adresse resolue de puts est affichee. libc_base = puts_leak - puts_offset. Etape 2 — Lecture de la table d'environnement : La chaine parcourt environ en suivant les pointeurs jusqu'a trouver FLAG=....

**Expected:** [0..71]   padding
[72..79]  canary
[80..87]  saved rbp (junk)
[88..]    pop rdi; ret -> puts@GOT -> puts@plt -> retour boucle
...
[88..]    pop rdi -> 1 (fd stdout)
          pop rsi -> environ_ptr
          pop rdx -> taille
          syscall write

### analysis: Resultat

Le flag a ete extrait de la variable d'environnement FLAG= du processus distant et soumis avec succes.

Documented artifact:
FLAG=<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `pwn/pwn001.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn001.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
