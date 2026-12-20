---
id: challenge-soluci-n-al-reto-31-hc0n-christmas-ctf-c1fbad
name: Solución al reto 31: hc0n Christmas CTF
description: > Source: https://www.hackplayers.com/2020/02/solucion-al-reto-31-hc0n-christmas-ctf.html ### Solución al reto 31: hc0n Christmas CTF [ febrero 26, 2020 ](https://www.hackplayers.com/2020/02/solucion-al-reto-31-hc0n-christmas-ctf.html "permanent link") El reto está disponible en la plataforma tryhackme: <https://tryhackme.com/room/hc0nchristmasctf> [](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgWjLmCGOaW8t2RwjrKO7Edoi3JZUXK4oFOaAuykb74ThamCky_Ldc1ZP1HpW8KW14pnQ3vcRItQvg9ycfnoHIzTHEFNLgyHFtQd6W684wZlq4G6qvCE0Oxdt11_I9Pf1LlrC0xcjkRjnM/s1600/hc0nchristmasctf01.jpg) Primero escanea
category: web
triggers: [soluci n al reto 31 hc0n christmas ctf, web, soluci, reto, hc0n, christmas, ctf]
tools: [nmap, ffuf, burp, nc, python3, ssh, vim]
artifacts: [.jpg]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups2-2026-12-03-a9416883707b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Solución al reto 31: hc0n Christmas CTF

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups2-2026-12-03-a9416883707b.json` (`TECH-9EF08CC18677BE32`)
**Source validation:** `imported`

## When to use

- Solución al reto 31: hc0n Christmas CTF
- web

## Steps

### 1. Reproduce the writeup

> Source: https://www.hackplayers.com/2020/02/solucion-al-reto-31-hc0n-christmas-ctf.html ### Solución al reto 31: hc0n Christmas CTF [ febrero 26, 2020 ](https://www.hackplayers.com/2020/02/solucion-al-reto-31-hc0n-christmas-ctf.html "permanent link") El reto está disponible en la plataforma tryhackme: <https://tryhackme.com/room/hc0nchristmasctf> [](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgWjLmCGOaW8t2RwjrKO7Edoi3JZUXK4oFOaAuykb74ThamCky_Ldc1ZP1HpW8KW14pnQ3vcRItQvg9ycfnoHIzTHEFNLgyHFtQd6W684wZlq4G6qvCE0Oxdt11_I9Pf1LlrC0xcjkRjnM/s1600/hc0nchristmasctf01.jpg) Primero escaneamos los puertos: nmap -sT --max-retries 1 10.10.119.56 -F

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
