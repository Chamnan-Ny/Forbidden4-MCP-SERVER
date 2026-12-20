# Broken Relay : Forensics · Analyse AD1 + déchiffrement relay.db

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09870605B03DB38F`
> Repository: DazBot13-boopt/hackerlab-benin-2026-wu
> Original path: forensics/hl-broken-relay.md
> Source: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/forensics/hl-broken-relay.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Hackerlab Benin 2026 Wu
**Difficulty:** 

## Description

Une image forensique AD1 d'une machine Windows compromise. Q1 : retrouver l'URL d'une plateforme secrète dans les artefacts browser. Q3 : déchiffrer 24 messages d'un salon de chat chiffré AES-256-GCM, puis décoder une couche de chiffrement maison sur le message final.

## Concept

Une image forensique AD1 d'une machine Windows compromise. Q1 : retrouver l'URL d'une plateforme secrète dans les artefacts browser. Q3 : déchiffrer 24 messages d'un salon de chat chiffré AES-256-GCM, puis décoder une couche de chiffrement maison sur le message final.

## Objective

Reproduce the documented solution for Broken Relay : Forensics · Analyse AD1 + déchiffrement relay.db and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Q1 : URL de RELAY
- Q3 : Conspiracy

## Tools

python

## Phases

### analysis: Q1 : URL de RELAY

L'artefact AD1 (~1.2 GB sur Mega) contient un profil Windows. Après extraction et décompression des chunks zlib, on grep les URLs : L'URL apparaît dans plusieurs emplacements du profil Edge : Top-sites shortcut avec le titre RELAY logins.json Firefox Cookies avec partitionKey correspondant

```bash
grep -oa 'https\?://[^ "]*relay[^ "]*' extracted/
```

**Expected:** http://relay-chat.nrv:8088/

### analysis: Q3 : Conspiracy

Sur le bureau de l'utilisateur thanos : channel.pdf (verrouillé avec le mot de passe nisrina) et cipher.exe. channel.pdf déverrouillé contient trois codes de salon : La base relay.db est dans le rootfs extrait de l'image. Chaque salon a un key_salt et un key_check ; les messages sont chiffrés AES-256-GCM avec le contexte AAD relay:message::. La clé est dérivée via scrypt sur le code de salon. Le contenu de chaque message est lui-même encodé avec un schéma custom de cipher.exe : marqueur ENC1:, c

**Expected:** 7V3E-VT8E-JC4W  → general
4DAX-QX7S-NPQX  → infra
676K-VBDM-56AZ  → archive
...
#n0rv3th_c1ph3r_1s_br0k3n

## Source

- Repository: `DazBot13-boopt/hackerlab-benin-2026-wu`
- Path: `forensics/hl-broken-relay.md`
- Commit: `facce28709e521f4750037cadaaef9d6356eb723`
- URL: https://github.com/DazBot13-boopt/hackerlab-benin-2026-wu/blob/facce28709e521f4750037cadaaef9d6356eb723/forensics/hl-broken-relay.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
