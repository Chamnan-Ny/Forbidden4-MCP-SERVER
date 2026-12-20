# PWN#003 — Notes Vault (UAF + freelist poisoning + system)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3AC61D11E53A38CE`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: pwn/pwn003.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn003.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

Service de notes interactif avec menu : Add, Free, Edit, View. Le binaire est un ELF x86-64 PIE non strippe. Aucune libc n'est fournie, mais le service distant utilise la meme glibc 2.42-13 que les challenges precedents. Le binaire contient un allocateur de pool personnalise avec des fonctions palloc et pfree ecrites a la main, et une freelist a pointeur encode (mangle).

## Concept

Service de notes interactif avec menu : Add, Free, Edit, View. Le binaire est un ELF x86-64 PIE non strippe. Aucune libc n'est fournie, mais le service distant utilise la meme glibc 2.42-13 que les challenges precedents. Le binaire contient un allocateur de pool personnalise avec des fonctions palloc et pfree ecrites a la main, et une freelist a pointeur encode (mangle).

## Objective

Reproduce the documented solution for PWN#003 — Notes Vault (UAF + freelist poisoning + system) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Allocateur de pool
- Allocateur de pool (command 2)
- Etape 1 — Fuite du heap et empoisonnement de la freelist
- Etape 2 — Fuite libc via puts@GOT

## Phases

### analysis: Allocateur de pool

Les allocations de taille 32 sont servies par un pool personnalise avec une freelist. Le pointeur suivant dans la freelist est encode par la fonction mangle : Lorsqu'un seul chunk est dans la freelist, le pointeur encode se decode simplement par ror(encoded, 13), car ptr = 0 (fin de liste) :

Documented artifact:
mangle(ptr, node) = ptr XOR rol(node, 13)

### analysis: Allocateur de pool (command 2)

Les allocations de taille 32 sont servies par un pool personnalise avec une freelist. Le pointeur suivant dans la freelist est encode par la fonction mangle : Lorsqu'un seul chunk est dans la freelist, le pointeur encode se decode simplement par ror(encoded, 13), car ptr = 0 (fin de liste) :

Documented artifact:
mangle(0, chunk) = 0 XOR rol(chunk, 13) = rol(chunk, 13)

### analysis: Etape 1 — Fuite du heap et empoisonnement de la freelist

1. Creer la note 0 (taille 32). 2. Liberer la note 0 (Free(0)). 3. Lire la note 0 (View(0)) : le chunk libere contient mangle(0, chunk) = rol(chunk, 13). Decoder par ror(encoded, 13) pour obtenir l'adresse du chunk. 4. Editer la note 0 (Edit(0)) : ecrire un pointeur encode qui redirige la freelist vers les metadonnees de la note 1 : 5. Deux allocations suivantes : La premiere retourne le chunk original. La deuxieme retourne la cible empoisonnee (metadonnees de la note 1).

Documented artifact:
target       = PIE_base + 0x40e0 + 24   (metadonnees de la note 1)
encoded_next = target XOR rol(chunk, 13)

### analysis: Etape 2 — Fuite libc via puts@GOT

La deuxieme allocation ecrit dans les metadonnees de la note 1 : fmt = puts@PLT (adresse calculee via la base PIE). content = puts@GOT (adresse calculee via la base PIE). View(1) appelle alors puts(puts@GOT), ce qui affiche l'adresse resolue de puts en libc. L'offset 0x82060 correspond a puts dans la glibc 2.42-13 identifiee sur le service distant. L'alignement page a ete verifie.

Documented artifact:
libc_base = puts_leak - 0x82060

### analysis: Resultat

Shell obtenu via system(). Le flag a ete lu et soumis avec succes.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `pwn/pwn003.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn003.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
