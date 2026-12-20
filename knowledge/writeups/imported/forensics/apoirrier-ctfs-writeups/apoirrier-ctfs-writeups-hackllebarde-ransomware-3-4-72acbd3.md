# Hackllebarde ransomware [3/4]

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88A27A32B10B2FFE`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Forensics/Ransomware3.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Forensics/Ransomware3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

On nous donne le dump d'une clé USB. Je l'ouvre avec Autopsy pour voir ce qu'il y a dedans. On trouve quelques fichiers intéressants: 3 images de chat 1 autre image de chat nommée document_secret.pdf 1 fichier ZIP data.zip

## Concept

Reproduce the documented solution for Hackllebarde ransomware [3/4] and recover the flag.

## Objective

Reproduce the documented solution for Hackllebarde ransomware [3/4] and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/4 snippets parsed; none executed.

## Indicators

- Partie 1: casser le ZIP
- Partie 1: casser le ZIP (command 2)
- Partie 2: ouvrir la base de données
- Partie 2: ouvrir la base de données (command 2)

## Tools

file, john, cyberchef, autopsy

## Phases

### analysis: Partie 1: casser le ZIP

Le fichier ZIP est protégé par mot de passe, donc j'essaie de l'ouvrir avec JohntheRipper. Pour cela, j'extrais le hash du mot de passe: Puis je cracke le mot de passe avec une liste de mots de passe: On obtient donc le mot de passe, et on peut extraire le contenu de l'archive. On obtient une base de donnée de mots de passe stockage.kdbx.

```bash
~/john/run/zip2john data.zip > johndata.zip
```

### analysis: Partie 1: casser le ZIP (command 2)

Le fichier ZIP est protégé par mot de passe, donc j'essaie de l'ouvrir avec JohntheRipper. Pour cela, j'extrais le hash du mot de passe: Puis je cracke le mot de passe avec une liste de mots de passe: On obtient donc le mot de passe, et on peut extraire le contenu de l'archive. On obtient une base de donnée de mots de passe stockage.kdbx.

```bash
~/john/run/john  --wordlist=rockyou.txt johnzip
```

### analysis: Partie 2: ouvrir la base de données

J'ai d'abord tenté d'ouvrir la base de données avec rockyou.txt, mais cela n'a rien donné. Après quelques jours passés à chercher si un mot de passe n'était pas caché dans les images ou le reste de la clé USB, j'ai finalement abandonné et acheté un indice: Une fois que vous avez cassé un mot de passe, pas besoin de repartir de zéro... Ah, donc il faut probablement partir du mot de passe trouvé ! Mes idées pour le cracker: trouver des variations de ce mot de passe faire une liste avec 2 mots angl

```bash
echo -n "kitty1" >> johnkdbx && ~/john/run/k
eepass2john -k kitty_cute1.jpg stockage.kdbx >> johnkdbx
```

### analysis: Partie 2: ouvrir la base de données (command 2)

J'ai d'abord tenté d'ouvrir la base de données avec rockyou.txt, mais cela n'a rien donné. Après quelques jours passés à chercher si un mot de passe n'était pas caché dans les images ou le reste de la clé USB, j'ai finalement abandonné et acheté un indice: Une fois que vous avez cassé un mot de passe, pas besoin de repartir de zéro... Ah, donc il faut probablement partir du mot de passe trouvé ! Mes idées pour le cracker: trouver des variations de ce mot de passe faire une liste avec 2 mots angl

```bash
~/john/run/john --wordlist=agentkitty --rule
s=All johnkdbx
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Forensics/Ransomware3.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Forensics/Ransomware3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
