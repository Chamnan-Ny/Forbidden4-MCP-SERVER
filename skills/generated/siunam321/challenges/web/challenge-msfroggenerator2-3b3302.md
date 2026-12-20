---
id: challenge-msfroggenerator2-3b3302
name: msfroggenerator2
description: Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: web
triggers: [msfroggenerator2, general, picoctf]
tools: [burpsuite, file, docker]
artifacts: [.gz, .json, .yml, .txt, .conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-ed46efb69de1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# msfroggenerator2

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-ed46efb69de1.json` (`TECH-DC5B929A65E893A9`)
**Source validation:** `imported`

## When to use

- msfroggenerator2
- general
- picoCTF

## Steps

### 1. Enumeration

Home page: Hmm... We can add some decorators, then share and export the image? In this challenge, we can download the source code: But before we look into those files, let's have a quick look of the application. Let's try the "Share" button: Burp Suite HTTP history: When we click that, it'll send a POST request to /api/create with JSON data of our decorators' location and type. If error, it responses an ID. Then, it'll use that ID to send another GET request to /, with parameter id. After that,

```bash
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/msfroggenerator2)-[2023.03.18|13:51:17(HKT)]
└> file msfroggenerator2.tar.gz
msfroggenerator2.tar.gz: gzip compressed data, from Unix, original size modulo 2^32 256000
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/msfroggenerator2)-[2023.03.18|13:51:21(HKT)]
└> tar xvf msfroggenerator2.tar.gz
./
./api/
./api/.dockerignore
./api/Dockerfile
./api/package-lock.json
./api/package.json
./api/web.js
./bot/
./bot/.dockerignore
./bot/Dockerfile
./bot/bot.js
./bot/entrypoint.sh
./bot/package-lock.json
./bot/package.json
./bot/start_display.sh
./bot/web.js
./docker-compose.yml
./flag.txt
./openresty/
./openresty/static/
./openresty/static/designer.css
./openresty/static/designer.js
./openresty/static/index.html
./openresty/static/konva.min.js
./openresty/web.conf
./traefik/
./traefik/traefik.yml
./traefik/web.yml
```

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
