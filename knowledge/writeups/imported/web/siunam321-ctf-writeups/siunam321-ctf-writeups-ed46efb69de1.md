# msfroggenerator2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC5B929A65E893A9`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/Web-Exploitation/msfroggenerator2/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/msfroggenerator2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Concept

Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Objective

Reproduce the documented solution for msfroggenerator2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

burpsuite, file, docker

## Phases

### enumeration: Enumeration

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

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/Web-Exploitation/msfroggenerator2/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/msfroggenerator2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
