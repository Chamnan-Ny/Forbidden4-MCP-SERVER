# Breizh Boot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C57A250E028A4311`
> Repository: BreizhCTF/breizhctf-2025
> Original path: hardware/breizh-boot-1/src/files/README.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/hardware/breizh-boot-1/src/files/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Le premier challenge vise à contourner le secure-boot suivant : L'instruction bootm permet de lancer linux et donc obtenir le flag (si l'image n'est pas corrompue...) !

## Concept

Le premier challenge vise à contourner le secure-boot suivant : L'instruction bootm permet de lancer linux et donc obtenir le flag (si l'image n'est pas corrompue...) !

## Objective

Reproduce the documented solution for Breizh Boot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Breizh-Boot #1
- Infra
- Infra (command 2)
- Infra (command 3)

## Tools

netcat, python, file, docker

## Phases

### analysis: Breizh-Boot #1

Le premier challenge vise à contourner le secure-boot suivant : L'instruction bootm permet de lancer linux et donc obtenir le flag (si l'image n'est pas corrompue...) !

```bash
#!/bin/sh

# barebox/defaultenv/defaultenv-2-base/init/_secure_boot.sh

# Define color escape codes
BLUE="\e[34m"
RED="\e[31m"
RESET="\e[0m"

echo -e "${BLUE}[BREIZH-BOOT]${RESET} Starting boot in secure-mode!"

# Mount partition
mkdir -p /boot
mount /dev/virtioblk0 /boot

# Run CRC32 (from barebox) with verification
crc32 -f /boot/fitImage -v 0x13371337
sh
# Check if CRC32 command failed
if [ $? -ne 0 ]; then
    echo -e "${BLUE}[BREIZH-BOOT]${RESET} CRC verification ${RED}failed${RESET}! Powering off..."
    echo -e "${BLUE}[BREIZH-BOOT]${RESET} CRC must match ${RED}0x13371337${RESET}"
    poweroff
fi

# CRC check passed, proceed with boot
echo -e "${BLUE}[BREIZH-BOOT]${RESET} CRC verification passed! Booting..."
bootm /boot/fitImage
```

### analysis: Infra

Ce challenge met en place divers mécanismes afin de démarrer une image Linux via un secure-boot personnalisé. Script de vérification du secure-boot (vérifie si la fitImage est conforme) 1. qemu-system-riscv64 Qemu est le logiciel qui permet de virtualiser un processeur, des périphériques, etc. Ici, une puce risc-v avec 2 disques est simulé. Le premier disque contient le flag dans un système de fichier EXT-4. Le deuxième disque contient une fitImage dans un système de fichier FAT. Une fitImage co

```bash
#!/bin/sh
echo "#### WELCOME IN BREIZH-Linux ###"

echo " ______                 _         _           _        _                "
echo "(____  \               (_)       | |         | |      (_)                     "
echo " ____)  )  ____   ____  _  _____ | | _   ___ | |       _  ____   _   _  _   _ "
echo "|  __  (  / ___) / _  )| |(___  )| || \ (___)| |      | ||  _ \ | | | |( \ / )"
echo "| |__)  )| |    ( (/ / | | / __/ | | | |     | |_____ | || | | || |_| | ) X ( "
echo "|______/ |_|     \____)|_|(_____)|_| |_|     |_______)|_||_| |_| \____|(_/ \_)"

# Populate rootfs
mkdir /proc /sys /tmp
mount -t proc none /proc
mount -t sysfs none /sys
mount -t tmpfs none /tmp

# Populate /dev
mdev -s

# Mount flag drive
mkdir /mnt
mount /dev/vdb /mnt

echo -e "\nFlag is: \n"
cat /mnt/flag.txt

/bin/sh
poweroff
```

### analysis: Infra (command 2)

Ce challenge met en place divers mécanismes afin de démarrer une image Linux via un secure-boot personnalisé. Script de vérification du secure-boot (vérifie si la fitImage est conforme) 1. qemu-system-riscv64 Qemu est le logiciel qui permet de virtualiser un processeur, des périphériques, etc. Ici, une puce risc-v avec 2 disques est simulé. Le premier disque contient le flag dans un système de fichier EXT-4. Le deuxième disque contient une fitImage dans un système de fichier FAT. Une fitImage co

Documented artifact:
eg. python3 client.py fitImage bzh.ctf 1337

usage: client.py [-h] file_path ip port

Client for flashing and booting a RISC-V chip.

positional arguments:
  file_path   Path to fitImage file
  ip          Server IP
  port        Server port

options:
  -h, --help  show this help message and exit

### analysis: Infra (command 3)

Ce challenge met en place divers mécanismes afin de démarrer une image Linux via un secure-boot personnalisé. Script de vérification du secure-boot (vérifie si la fitImage est conforme) 1. qemu-system-riscv64 Qemu est le logiciel qui permet de virtualiser un processeur, des périphériques, etc. Ici, une puce risc-v avec 2 disques est simulé. Le premier disque contient le flag dans un système de fichier EXT-4. Le deuxième disque contient une fitImage dans un système de fichier FAT. Une fitImage co

Documented artifact:
Menu:
1. Flash chip memory
2. Boot chip
3. Kill all QEMU processes running
4. Exit

### analysis: Test en local

1. Extraire les fichiers du challenge tar xvzf breizh_boot_1.tar.gz 2. Modifier le fichier fitImage 3. Lancer le setup du challenge via docker compose up --build 4. Tester votre solution : python3 client.py fitImage localhost 1337 Si vous avez résolu le challenge, vous devriez voir le flag s'afficher. Vous pouvez ensuite utiliser client.py sur l'instance du BreizhCTF, pour récupérer le vrai flag sur le serveur.

Documented artifact:
Flag is:

<REDACTED_FLAG>

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `hardware/breizh-boot-1/src/files/README.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/hardware/breizh-boot-1/src/files/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
