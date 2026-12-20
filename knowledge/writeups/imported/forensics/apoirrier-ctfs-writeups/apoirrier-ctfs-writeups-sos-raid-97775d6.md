# SOS RAID

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46DD30DBA5232513`
> Repository: apoirrier/CTFs-writeups
> Original path: 404CTF2022/Forensics/RAID.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Forensics/RAID.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 404 CTF 2022
**Difficulty:** 

## Description

Comme conseillé par le manuel, je vais voir la page Wikipedia. J'y apprends la structure d'un volume RAID: la donnée à sauvegarder est découpée en blocs. Puis, s'il y a N disques, alors la donnée est découpée en paquets de N-1 blocs. Pour chaque paquet de N-1 blocs, un disque est choisi (d'abord le disque N-1, puis N-2, etc...). Les autres disques vont contenir chaque bloc, et le disque choisi contient la somme des N-1 blocs. Ainsi, la perte d'un seul disque permet de retrouver la donnée. On nous donne ici 2 disques, et vu leur nom on sait qu'on a les disques 0 et 1, donc on suppose qu'il manque le disque 2, et on va reconstruire la donnée.

## Concept

Reproduce the documented solution for SOS RAID and recover the flag.

## Objective

Reproduce the documented solution for SOS RAID and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, binwalk

## Phases

### exploitation: Solution

Si la donnée initiale est composée des blocs B0, B1, B2, ..., alors la répartition dans les disques est faite ainsi: On peut donc reconstruire le disque original ainsi: On obtient alors le disque original. J'extrais les fichiers à l'intérieur grâce à binwalk -e disk.img: il y a deux archives ZIP, et l'archive contenant flag.txt contient le flag. Flag:

```python
with open("disk0.img", "rb") as f:
    disk0 = f.read()
with open("disk1.img", "rb") as f:
    disk1 = f.read()

disk2 = []
for i in range(len(disk0)):
    disk2.append(disk0[i] ^ disk1[i])
disk2 = bytes(disk2)

disks = [disk0, disk1, disk2]

current_save = 2
with open("disk.img", "wb") as f:
    for i in range(len(disk0)):
        for j in range(3):
            if j == current_save:
                continue
            f.write(bytes([disks[j][i]]))
        current_save -= 1
        if current_save < 0:
            current_save += 3
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `404CTF2022/Forensics/RAID.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/404CTF2022/Forensics/RAID.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
