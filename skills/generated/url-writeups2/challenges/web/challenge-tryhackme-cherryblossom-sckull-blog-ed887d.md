---
id: challenge-tryhackme-cherryblossom-sckull-blog-ed887d
name: TryHackMe - CherryBlossom - sckull - Blog
description: > Source: https://sckull.github.io/posts/cherryblossom/ # TryHackMe - CherryBlossom [sckull](https://sckull.github.io/about/) · February 21, 2020 · 2 min read · CherryBlossom es una maquina de TryHackMe, expone SMB donde encontramos una imagen codificada, por medio de esteganografia obtuvimos un wordlist y usuario, tras ejecutar Hydra a SSH obtuvimos acceso. Realizamos movimiento lateral crackeando la contraseña de un backup de shadow. Para escalar privilegios explotamos una vulnerabilidad en sudo.
category: web
triggers: [tryhackme - cherryblossom - sckull - blog, web, tryhackme, cherryblossom, sckull, blog]
tools: [hydra, nc, ssh, vim]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-b49e7e5ba8da
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe - CherryBlossom - sckull - Blog

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-b49e7e5ba8da.json` (`TECH-59624648262E086D`)
**Source validation:** `imported`

## When to use

- TryHackMe - CherryBlossom - sckull - Blog
- web

## Steps

### 1. Room

[CherryBlossom](https://tryhackme.com/room/cherryblossom) DescripcionBoot-to-root with emphasis on crypto and password cracking. Puntos90 DificultadDIFICIL Maker[MuirlandOracle](https://tryhackme.com/p/MuirlandOracle)

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Recon

### nmap Escaneo de puertos tcp, nmap nos muestra el puerto smb (445,139) y el puerto ssh (22) abiertos. bash 1# Nmap 7.80 scan initiated Fri Feb 21 18:25:06 2020 as: nmap -p- -sV -o nmap_scan 10.10.214.121 2Nmap scan report for 10.10.214.121 3Host is up (0.28s latency). 4Not shown: 65532 closed ports 5PORT STATE SERVICE VERSION 622/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 7139/tcp open netbios-ssn Samba smbd 3.X - 4.X (workgroup: WORKGROUP) 8445/tcp open netbios-ssn Samba smbd 3.X - 4.X (workgroup: WORKGROUP) 9Service Info: Host: UBUNTU; OS: Linux; CPE: cpe:/o:linux:linux_kernel 10 11Service detection performed. Please report any incorrect results at https:/

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. User - lily

### Hydra - SSH Encontramos un archivo CTD, en su interior vemos un “diario” que pertenece a Johan, en donde explica que esta escribiendo un wordlist super seguro. Utilizamos el wordlist cherry-blossom.list con el usuario Lily junto con hydra y obtenemos la contraseña en el servicio SSH: bash 1root@aoiri:~/tryhackme/cherryblossom# hydra -l lily -P wordlists/cherry-blossom.list ssh://10.10.76.210 2Hydra v9.0 (c) 2019 by van Hauser/THC - Please do not use in military or secret service organizations, or for illegal purposes. 3 4Hydra (https://github.com/vanhauser-thc/thc-hydra) starting at 2020-02-21 23:44:12 5[WARNING] Many SSH configurations limit the number of parallel tasks, it is recommend

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. User - Johan

Los archivos de backup siempre tienen cosas interesantes, en esta maquina encontramos un backup de las contraseñas de **/etc/shadow** , utilizamos john para crackear las contraseña de johan. Utilizamos el wordlist que encontramos antes: bash 1➜ john shadow_hashes --wordlist=/home/sckull/vmware/share/ctf/tmp/wordlists/cherry-blossom.list 2Loaded 2 password hashes with 2 different salts (crypt, generic crypt(3) [?/64]) 3Press 'q' or Ctrl-C to abort, almost any other key for status 40g 0:00:00:12 27% 0g/s 222.5p/s 452.9c/s 452.9C/s $hickory$..$happiness 50g 0:00:00:23 52% 0g/s 225.1p/s 454.5c/s 454.5C/s $3x!4l!f3..$20robyn06$ 6[... snip ...s] (johan) 71g 0:00:00:36 100% 0.02721g/s 270.0p/s 452.

**Expected:** Section objective confirmed; continue to the next documented step.

### 5. Privesc

Utilizamos sudo, pero notamos que al ingresar la contraseña, esta, se muestra en pantalla como asteriscos (esto nos recuerda a la maquina [**SUDO**](https://tryhackme.com/room/sudovulnsbof)): Utilizamos el exploit de **CVE-2019-18364** para explotar la vulnerabilidad de buffer overflow que tiene sudo: Obtenemos una shell con usuario root y nuestra flag **root.txt**. #### Written by sckull eJPT · eCPPT · eMAPT [Prev TryHackMe - Password Cracking](https://sckull.github.io/posts/password_cracking_thm/)[Next TryHackMe - KnockKnock](https://sckull.github.io/posts/knockknock/)

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
