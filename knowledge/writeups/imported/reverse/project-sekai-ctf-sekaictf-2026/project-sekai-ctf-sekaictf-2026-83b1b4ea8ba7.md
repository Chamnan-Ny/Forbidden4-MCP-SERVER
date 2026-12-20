# Chibile CTF — server deployment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-38B947901BB81E15`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: reverse/Chibile/challenge/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/challenge/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

The RSA keypair is fixed: server_private.pem must stay the one whose public half is embedded in net.c. Do not regenerate it, or every handshake breaks.

## Concept

The RSA keypair is fixed: server_private.pem must stay the one whose public half is embedded in net.c. Do not regenerate it, or every handshake breaks.

## Objective

Reproduce the documented solution for Chibile CTF — server deployment and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build + run
- Build + run (command 2)
- server.env (gate config)

## Tools

file, docker

## Phases

### analysis: Build + run

tools/ship_obfuscated.ps1 copies the four files above into deploy/ and writes deploy/server.env. After the final ship (with real flag.png in src/server/): Or plain Docker:

```bash
docker compose -f deploy/docker-compose.yml up -d --build
docker compose -f deploy/docker-compose.yml logs -f   # should print: listening on 0.0.0.0:1337
```

### analysis: Build + run (command 2)

tools/ship_obfuscated.ps1 copies the four files above into deploy/ and writes deploy/server.env. After the final ship (with real flag.png in src/server/): Or plain Docker:

```bash
docker build -t chibile-server deploy/
docker run -d --env-file deploy/server.env -p 1337:1337 chibile-server
```

### analysis: server.env (gate config)

Format is KEY=VALUE (Docker env). Values come from dist/server_env.ps1: CHIBILE_DLL_TEXT_SHA256 (and the game hash) change on every obfuscation run, so always rebuild the image from the final ship's server.env. Never set CHIBILE_DEBUG_SECRETS in production — it prints the per-session answer.

Documented artifact:
CHIBILE_BK_UM=
CHIBILE_BK_KM=
CHIBILE_GAME_TEXT_SHA256=
CHIBILE_DLL_TEXT_SHA256=
CHIBILE_CPUID_VENDOR=GenuineIntel
CHIBILE_PORT=1337

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `reverse/Chibile/challenge/README.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
