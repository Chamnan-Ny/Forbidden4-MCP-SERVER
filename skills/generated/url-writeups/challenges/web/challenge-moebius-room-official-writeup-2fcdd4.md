---
id: challenge-moebius-room-official-writeup-2fcdd4
name: Moebius room official writeup
description: > Source: https://enricocavalli.github.io/writeups/THM/Moebius-room-official-writeup # From SQLi to LFI In this room I want to give the opportunity to play with a very cool technique to transform a LFI to RCE. We will have some limitations though, given by disabled functions. Before starting be sure to have a look to cute cats, and of course do not miss the Schrödinger one or the fun QR code! Our starting point is `album.php` which is vulnerable to SQLi. The SQLi is (almost) trivial to exploit but we do not find anything useful in the db. We can investigate the db structure: here I’m showing o
category: web
triggers: [moebius room official writeup, tryhackme, web, moebius, room, official, writeup]
tools: [sqlmap, nc, python3, ssh]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: url-writeups-2026-12-03-b9c930f646d4
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Moebius room official writeup

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `url-writeups-2026-12-03-b9c930f646d4.json` (`TECH-2AC96188998F74D8`)
**Source validation:** `imported`

## When to use

- Moebius room official writeup
- TryHackMe
- web

## Steps

### 1. Reproduce the writeup

> Source: https://enricocavalli.github.io/writeups/THM/Moebius-room-official-writeup # From SQLi to LFI In this room I want to give the opportunity to play with a very cool technique to transform a LFI to RCE. We will have some limitations though, given by disabled functions. Before starting be sure to have a look to cute cats, and of course do not miss the Schrödinger one or the fun QR code! Our starting point is `album.php` which is vulnerable to SQLi. The SQLi is (almost) trivial to exploit but we do not find anything useful in the db. We can investigate the db structure: here I’m showing output from `sqlmap` used with option `--sql-shell`. Somehow my version of sqlmap is not able to

**Expected:** Flag recovered.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
