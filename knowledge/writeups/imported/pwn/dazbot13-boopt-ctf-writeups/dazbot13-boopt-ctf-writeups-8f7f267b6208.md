# PWN#002 — Deep Vault Terminal (PIE + pext ROP + open/read/write)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-528C053042BD2D01`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: pwn/pwn002-notes.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn002-notes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

Deuxieme challenge de la serie Vault Terminal. Le binaire est un ELF x86-64 avec PIE actif et strippe (pas de symboles). Il utilise la meme libc que PWN#001 (Debian GLIBC 2.42-13). Le filtre seccomp est plus precis cette fois : un filtre BPF brut qui bloque uniquement execve (59) et openat (257), mais laisse passer open (2).

## Concept

Deuxieme challenge de la serie Vault Terminal. Le binaire est un ELF x86-64 avec PIE actif et strippe (pas de symboles). Il utilise la meme libc que PWN#001 (Debian GLIBC 2.42-13). Le filtre seccomp est plus precis cette fois : un filtre BPF brut qui bloque uniquement execve (59) et openat (257), mais laisse passer open (2).

## Objective

Reproduce the documented solution for PWN#002 — Deep Vault Terminal (PIE + pext ROP + open/read/write) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Fuite PIE depuis le banner
- Gadgets : pas de `pop rdi` classique
- Etape 1 — Fuite libc
- Resultat

## Phases

### analysis: Fuite PIE depuis le banner

Au demarrage, le service affiche un banner contenant un sceau : La valeur imprimee correspond a base + 0x13a6. La base PIE est donc seal_value - 0x13a6.

**Expected:** Vault seal: %016lx

### analysis: Gadgets : pas de `pop rdi` classique

Le binaire ne contient pas de gadget pop rdi; ret classique. L'auteur a plante un trio de gadgets utilisant l'instruction BMI2 pext : Ce trio permet de charger rdi a partir de rax et rcx, qui sont controles via d'autres gadgets de pile. L'identification de ces gadgets dans un binaire strippe necessite un scan exhaustif des opcodes.

**Expected:** pext rdi, rax, rcx

### analysis: Etape 1 — Fuite libc

Chaine ROP utilisant les gadgets pext pour charger rdi avec l'adresse de puts@GOT (calculee via la base PIE), puis appeler puts@PLT : La chaine ROP : 1. Charge rdi = puts@GOT via le trio pext. 2. Appelle puts@PLT pour afficher l'adresse resolue de puts. 3. Retourne a la machine d'etat a l'offset PIE + 0x1676 pour relancer la boucle. Resultat : libc_base = puts_leak - puts_offset_glibc_2.42.

**Expected:** padding[72] + canary[8] + rbp[8] + ROP_chain

### analysis: Resultat

Le flag a ete lu depuis /flag/flag.txt via la chaine open + read + write et soumis avec succes.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `pwn/pwn002-notes.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn002-notes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
