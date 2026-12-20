---
id: challenge-the-great-escape-6b2f0f
name: The Great Escape
description: Our devs have created an awesome new site. Can you break out of the sandbox?
category: crypto
triggers: [the great escape, hash_cracking, unknown, great, escape]
tools: [nmap, feroxbuster, dirb, curl, python, strings, file, hydra, openssl, git, docker]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-8810c2d9f51b
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# The Great Escape

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-8810c2d9f51b.json` (`TECH-53E9937C637B93D7`)
**Source validation:** `imported`

## When to use

- The Great Escape
- hash_cracking
- Unknown

## Steps

### 1. A Simple Webapp

Start off with a simple webapp. Can you find the hidden flag? Answer the questions below Find the flag hidden in the webapp Some well known files may offer some help <REDACTED_FLAG>*

**Expected:** ┌──(witty㉿kali)-[~/Downloads] └─$ rustscan -a {target_ip} --ulimit 5500 -b 65535 -- -A -Pn .----. .-. .-. .----..---. .----. .---. .--. .-. .-. | {} }| { } |{ {__ {_ _}{ {__ / ___} / {} \ | `| | | .-. \| {_} |.-._} } | | .-._} }\ }/ /\ \| |\ | `-' `-'`-----'`----' `-' `----' `---' `-' `-'`-' `-' The Modern Day Port Scanner. ________________________________________ : https://discord.gg/GFrQsGy : : https://github.com/RustScan/RustScan : -------------------------------------- 🌍HACK THE PLANET🌍 [~] 

### 2. Root! Root?

There's a flag hidden by root on one of the machines. Can you find it? Answer the questions below Find the root flag? Silly devs leaving their backups lying around... <REDACTED_FLAG>*

**Expected:** http://{target_ip}/exif-util/ uploading an img EXIF: ---------------------- [JPEG] Compression Type - Baseline [JPEG] Data Precision - 8 bits [JPEG] Image Height - 533 pixels [JPEG] Image Width - 800 pixels [JPEG] Number of Components - 3 [JPEG] Component 1 - Y component: Quantization table 0, Sampling factors 2 horiz/2 vert [JPEG] Component 2 - Cb component: Quantization table 1, Sampling factors 1 horiz/1 vert [JPEG] Component 3 - Cr component: Quantization table 1, Sampling factors 1 horiz/1 

### 3. The Great Escape

You thought you had root. But the root on a docker container isn't all that helpful. Find the secret flag Answer the questions below Find the real root flag <REDACTED_FLAG>* [[Lookback]]

**Expected:** ┌──(witty㉿kali)-[~/Downloads] └─$ cat knock_port.sh #! /bin/bash curl http://{target_ip}:42 -m 1 sleep 1 curl http://{target_ip}:1337 -m 1 sleep 1 curl http://{target_ip}:10420 -m 1 sleep 1 curl http://{target_ip}:6969 -m 1 sleep 1 curl http://{target_ip}:63000 -m 1 ┌──(witty㉿kali)-[~/Downloads] └─$ man curl | grep '\--max-time' See also -m, --max-time. See also -m, --max-time and --connect-timeout. Added in 7.59.0. See also --no-keepalive and -m, --max-time. -m, --max-time If -m, --max-time is 

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
