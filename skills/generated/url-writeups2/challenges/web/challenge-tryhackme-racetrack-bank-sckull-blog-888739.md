---
id: challenge-tryhackme-racetrack-bank-sckull-blog-888739
name: TryHackMe - Racetrack Bank - sckull - Blog
description: > Source: https://sckull.github.io/posts/racetrackbank/ # TryHackMe - Racetrack Bank [sckull](https://sckull.github.io/about/) · May 12, 2020 · 4 min read · Racetrack Bank es una maquina de TryHackMe involucra transferencia asincrona para ganar privilegios en una aplicacion web lo que nos dio acceso a la maquina tras ejecutar una shell inversa. Escalamos privilegios modificando un script utilizado por un CronJob.
category: web
triggers: [tryhackme - racetrack bank - sckull - blog, web, tryhackme, racetrack, bank, sckull, blog]
tools: [nc]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-5b04a2ad05e7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# TryHackMe - Racetrack Bank - sckull - Blog

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-5b04a2ad05e7.json` (`TECH-D7BFBA4ED30EDB10`)
**Source validation:** `imported`

## When to use

- TryHackMe - Racetrack Bank - sckull - Blog
- web

## Steps

### 1. Room

[Racetrack Bank](https://tryhackme.com/room/racetrackbank) DescripcionIt's time for another heist. Puntos110 DificultadDIFICIL Maker[deltatemporal](https://tryhackme.com/p/deltatemporal)

**Expected:** Section objective confirmed; continue to the next documented step.

### 2. Recon

### nmap bash 1Escaneo de puertos tcp, nmap nos muestra el puerto http (80) y el puerto ssh (22) abiertos. 2# Nmap 7.80 scan initiated Tue May 12 17:18:37 2020 as: nmap -sV -o nmap_scan_mini racetrackbank.thm 3Nmap scan report for racetrackbank.thm (10.10.163.203) 4Host is up (0.36s latency). 5Not shown: 998 filtered ports 6PORT STATE SERVICE VERSION 722/tcp open ssh OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0) 880/tcp open http nginx 1.14.0 (Ubuntu) 9Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel 10 11Service detection performed. Please report any incorrect results at https://nmap.org/submit/ . 12# Nmap done at Tue May 12 17:20:04 2020 -- 1 IP address (1 host up) sc

**Expected:** Section objective confirmed; continue to the next documented step.

### 3. Cuenta Premium con Wfuzz

Creamos una segunda cuenta, para poder regalar `Gold` a esta desde la primera cuenta. Le damos `1 Gold` a pika desde test, y al hacer esto, test se queda en 0 y pika tiene 2, entonces, dependiendo de cuantas `Gold` tengamos, esa cantidad podemos regalar, hay que mencionar que se tarda en realizar la transaccion. Hasta este punto, no habia otra parte en donde podriamos realizar alguna explotacion, por lo que _podríamos_ crear 10 mil cuentas y utilizar esas cuentas para dar a una sola los `10,000 Gold` para comprar una cuenta premium y ver lo que hay ahí pero no seria lo mejor. Regresamos y revisamos el nombre de la maquina para ver si tenemos una alguna pista como en la maquina [**Mango - Hac

**Expected:** Section objective confirmed; continue to the next documented step.

### 4. Privesc

Dentro de la maquina encontramos un binario el cual tiene permisos root, pero al anlizarlo y ejecutarlo no se pudo hacer mayor cosa. Utilizamos pspy para ver los cron job, y encontramos uno que ejecuta `cleanupscript.sh` que se encuentra en `/home/brian/cleanup/`. Cambiamos de nombre al archivo, creamos uno nuevo con el mismo nombre y agregamos un comando para obtener la flag root.txt, esperamos y obtuvimos el contenido. Agregamos una shell inversa al archivo y obtenemos una shell con usuario root. #### Written by sckull eJPT · eCPPT · eMAPT [Prev HackTheBox - Obscurity](https://sckull.github.io/posts/obscurity/)[Next TryHackMe - Iron Corp](https://sckull.github.io/posts/ironcorp/)

**Expected:** Section objective confirmed; continue to the next documented step.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
