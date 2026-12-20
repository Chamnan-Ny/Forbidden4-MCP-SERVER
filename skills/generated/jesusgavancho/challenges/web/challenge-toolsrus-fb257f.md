---
id: challenge-toolsrus-fb257f
name: ToolsRus
description: Your challenge is to use the tools listed below to enumerate a server, gathering information along the way that will eventually lead to you taking over the machine. This task requires you to use the following tools: Dirbuster Hydra Nmap Nikto Metasploit What directory can you find, that begins with a "g"? Use dirbuster guidelines* Whose name can you find from this directory? bob* What directory has basic authentication? protected* What is bob's password to the protected part of the website? Use Hydra bubbles* What other port that serves a webs service is open on the machine? Use nmap 1234* Goi
category: web
triggers: [toolsrus, sql_injection, unknown]
tools: [nmap, feroxbuster, dirb, nikto, file, hydra]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-6ff2d561d450
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# ToolsRus

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-6ff2d561d450.json` (`TECH-61FB033DF02D584A`)
**Source validation:** `imported`

## When to use

- ToolsRus
- sql_injection
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ┌──(kali㉿kali)-[~/Downloads] └─$ sudo nmap -sC -sV -T4 -A -Pn -sS -n -O {target_ip} Starting Nmap 7.92 ( https://nmap.org ) at 2022-09-26 16:34 EDT Nmap scan report for {target_ip} Host is up (0.23s latency). Not shown: 996 closed tcp ports (reset) PORT STATE SERVICE VERSION 22/tcp open ssh OpenSSH 7.2p2 Ubuntu 4ubuntu2.8 (Ubuntu Linux; protocol 2.0) | ssh-hostkey: | 2048 1b:77:3d:d3:1f:ad:70:3c:7c:91:ea:b4:d0:27:4b:86 (RSA) | 256 2e:9e:54:a7:05:d4:f9:92:06:ef:a2:7a:dd:00:0e:1d (ECDSA) |_ 256 c0

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ┌──(kali㉿kali)-[~/Downloads] └─$ msfconsole , , / \ ((__---,,,---__)) (_) O O (_)_________ \ _ / |\ o_o \ M S F | \ \ _____ | * ||| WW||| ||| ||| =[ metasploit v6.2.18-dev ] + -- --=[ 2244 exploits - 1185 auxiliary - 398 post ] + -- -

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
