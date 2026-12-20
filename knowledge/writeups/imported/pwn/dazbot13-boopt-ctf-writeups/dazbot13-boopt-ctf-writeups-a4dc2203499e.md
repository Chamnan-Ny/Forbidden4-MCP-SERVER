# PWN#007 — Kernel Vault

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E712AF5F5F96CDAE`
> Repository: DazBot13-boopt/ctf-writeups
> Original path: pwn/pwn007-kernel-vault.md
> Source: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn007-kernel-vault.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Unknown
**Difficulty:** 

## Description

Un driver kernel custom /dev/vault tourne dans une VM QEMU (Linux 6.1.176). Le but est d'obtenir root et lire /root/flag.txt. Le handout fournit vmlinux (symboles), bzImage, initramfs.cpio.gz et run.sh.

## Concept

Un driver kernel custom /dev/vault tourne dans une VM QEMU (Linux 6.1.176). Le but est d'obtenir root et lire /root/flag.txt. Le handout fournit vmlinux (symboles), bzImage, initramfs.cpio.gz et run.sh.

## Objective

Reproduce the documented solution for PWN#007 — Kernel Vault and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SMAP désactivé : le kernel peut lire la mémoire userspace directement (pas de SMEP contournement nécessaire pour les données, seulement pour le code)
- SMEP activé : pas de retour direct vers du code userspace, mais la méthode commit_creds(&init_cred) n'en a pas besoin
- XOR obfuscation : le callback est protégé par un XOR avec une clé fixe, trivialement contournable une fois l'adresse de base connue
- L'allocation en kmalloc-32 pour data ET header (quand size ≤ 32) rend la réutilisation fiable

## Phases

### analysis: Structure interne

Table globale de 16 slots (pointeurs). Chaque slot possède un header de 32 octets (kmalloc-32) : Le buffer de données est alloué séparément via kmalloc(size).

Documented artifact:
offset 0x00 : callback obfusqué (XOR avec 0x6f6f56e06f2d7f60)
offset 0x08 : argument du callback
offset 0x10 : taille du buffer de données
offset 0x18 : pointeur vers le buffer de données

### analysis: Étape 1 : Neutraliser KASLR

La commande LEAK copie l'adresse de vault_ioctl vers userspace. On calcule le slide KASLR :

Documented artifact:
slide = leaked_addr - 0xffffffff8156efa0
commit_creds = 0xffffffff810a13b0 + slide
init_cred    = 0xffffffff82851000 + slide

### analysis: Étape 3 : Écrire le callback malveillant

WRITE slot 1 écrit dans data_1 (= ancien header_0), ce qui modifie les champs interprétés comme le header du slot 0 :

Documented artifact:
payload[0:8]  = XOR_KEY ^ commit_creds   (callback obfusqué)
payload[8:16] = &init_cred               (argument)

## Source

- Repository: `DazBot13-boopt/ctf-writeups`
- Path: `pwn/pwn007-kernel-vault.md`
- Commit: `71fa81a37e3725bc3e52100f0353e77d5884b185`
- URL: https://github.com/DazBot13-boopt/ctf-writeups/blob/71fa81a37e3725bc3e52100f0353e77d5884b185/pwn/pwn007-kernel-vault.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
